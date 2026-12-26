#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
#
# Tests the capability model:
#   - the LinkML and linkml-runtime releases match the ones that generated the files (DMO-016);
#   - capability.schema.json and capability.shacl.ttl match a fresh generation from
#     capability.yaml (DMO-014, DMO-015);
#   - every example in examples/valid/ passes linkml-validate and the generated JSON Schema, and
#     every one in examples/invalid/ fails both for the reason that its "# expect-json:" comment
#     names (DMO-017);
#   - when DATA_TYPES names a copy of the data types model, imports/data-types.yaml is the same
#     file (DMO-012).
#
# The model is documentation data (CAP-008): nothing here feeds a build. Run with the LinkML
# tools on the PATH, such as PATH=<venv>/bin:$PATH, after pip install -r model/requirements.txt.
# Environment: PYTHON (default python3), DATA_TYPES (optional), UPDATE=true to rewrite the
# generated files instead of checking them. When pyshacl is not importable, the SHACL check of
# the examples is skipped with a note; the shapes themselves are still generated and compared.
set -u -o pipefail
here="$(cd "$(dirname "$0")" && pwd)"
python=${PYTHON:-python3}
model="$here/capability.yaml"
fail=0

for pkg in linkml linkml-runtime; do
  want=$(sed -n "s/^$pkg==//p" "$here/requirements.txt")
  have=$($python -I -c "import importlib.metadata as m; print(m.version('$pkg'))" 2>/dev/null)
  if [ -z "$want" ] || [ "$have" != "$want" ]; then
    echo "FAIL: $pkg ${want:-(no pin in requirements.txt)} is required, found ${have:-none}"; exit 1
  fi
done

work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

generate() {
  case "$1" in
    capability.schema.json) gen-json-schema --top-class CapabilityDescriptor "$model" ;;
    capability.shacl.ttl) gen-shacl "$model" ;;
  esac
}
for f in capability.schema.json capability.shacl.ttl; do
  if ! generate "$f" > "$work/$f" 2>"$work/$f.log"; then
    echo "FAIL: cannot generate $f"; tail -3 "$work/$f.log"; fail=1
  elif [ "${UPDATE:-false}" = true ]; then
    cp "$work/$f" "$here/$f"
  elif ! cmp -s "$work/$f" "$here/$f"; then
    echo "FAIL: $f does not match capability.yaml; run with UPDATE=true and commit the result"
    diff -u "$here/$f" "$work/$f" | head -40; fail=1
  fi
done

if [ -n "${DATA_TYPES:-}" ] && ! cmp -s "$DATA_TYPES" "$here/imports/data-types.yaml"; then
  echo "FAIL: imports/data-types.yaml differs from $DATA_TYPES"; fail=1
fi

# linkml-validate, with the expected text of each invalid example.
linkml_check() { # mode file
  local out want status
  out=$(linkml-validate -s "$model" -C CapabilityDescriptor "$2" 2>&1); status=$?
  if [ "$1" = valid ]; then
    [ $status -eq 0 ] || { echo "FAIL: LinkML rejected valid example $2"; echo "$out" | tail -3; fail=1; }
  else
    want=$(sed -n 's/^# *expect-json: *//p' "$2")
    if [ $status -eq 0 ]; then
      echo "FAIL: LinkML accepted invalid example $2"; fail=1
    elif [ -z "$want" ] || ! grep -qF -- "$want" <<<"$out"; then
      echo "FAIL: LinkML rejected $2 for another reason:"; echo "$out" | tail -3; fail=1
    fi
  fi
}
mapfile -t valid < <(find "$here/examples/valid" -maxdepth 1 -name '*.yaml' | sort)
mapfile -t invalid < <(find "$here/examples/invalid" -maxdepth 1 -name '*.yaml' | sort)
for f in "${valid[@]}"; do linkml_check valid "$f"; done
for f in "${invalid[@]}"; do linkml_check invalid "$f"; done

# The generated JSON Schema on the same examples.
$python -I - "$here/capability.schema.json" "${valid[@]}" -- "${invalid[@]}" <<'EOF' || fail=1
import json, re, sys
import jsonschema, yaml
schema = json.load(open(sys.argv[1], encoding="utf-8"))
validator = jsonschema.Draft7Validator(schema)
args = sys.argv[2:]
split = args.index("--")
valid, invalid = args[:split], args[split + 1:]
status = 0
def load(p):
    with open(p, encoding="utf-8") as f:
        return yaml.safe_load(f)
def expected(p):
    with open(p, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"#\s*expect-json:\s*(.*\S)", line)
            if m:
                return m.group(1)
    return None
for p in valid:
    errors = list(validator.iter_errors(load(p)))
    if errors:
        print(f"FAIL: JSON Schema rejected valid example {p}: {errors[0].message}"); status = 1
for p in invalid:
    errors = [e.message for e in validator.iter_errors(load(p))]
    want = expected(p)
    if not errors:
        print(f"FAIL: JSON Schema accepted invalid example {p}"); status = 1
    elif want is None or not any(want in e for e in errors):
        print(f"FAIL: JSON Schema rejected {p} for another reason: {errors[0]}"); status = 1
sys.exit(status)
EOF

if $python -I -c 'import pyshacl' >/dev/null 2>&1; then
  echo "note: pyshacl is installed; the SHACL shapes are generated and compared, and the examples are checked by linkml-validate and the JSON Schema"
else
  echo "note: pyshacl is not installed, so the SHACL shapes are generated and compared only"
fi

[ $fail -eq 0 ] && echo "PASS"
exit $fail
