#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
# Tests examples/check-examples.py: the repository passes, and each broken copy under
# examples/broken/<case>/ fails for the reason that its expect.txt names. A case holds the files
# that replace their counterparts, at their path relative to the repository root, and an
# expect.txt with the regular expression that the failure message must match. The check reads
# text only; neither Maven nor Quarkus runs here (CAP-008).
#
# FPSOT_EXAMPLE_TOOLS=required, which the action setup-example-tools of fpsot-org/GitHub-Actions
# sets in CI, makes a missing PyYAML fail the run. Without it, as on a workstation, the script
# still needs PyYAML (pip install --require-hashes -r examples/requirements.txt).
set -uo pipefail
here=$(cd "$(dirname "$0")/.." && pwd)
check="$here/examples/check-examples.py"
fail=0
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

if ! python3 -I -c 'import yaml' >/dev/null 2>&1; then
  echo "FAIL: PyYAML is missing; install it with pip install --require-hashes -r examples/requirements.txt"
  exit 1
fi

if ! python3 -I "$check" "$here"; then
  echo "FAIL: the repository itself does not pass check-examples.py"; fail=1
fi

# A copy of what the check reads, with the files of one broken case laid over it.
for case_dir in "$here"/examples/broken/*/; do
  name=$(basename "$case_dir")
  copy="$tmp/$name"
  mkdir -p "$copy"
  cp -r "$here/examples" "$here/spec" "$here/support" "$copy/"
  rm -rf "$copy/examples/broken"
  pattern=$(cat "$case_dir/expect.txt")
  (cd "$case_dir" && find . -type f ! -name expect.txt -print0) | while IFS= read -r -d '' f; do
    mkdir -p "$copy/$(dirname "$f")"
    cp "$case_dir/$f" "$copy/$f"
  done
  out=$(python3 -I "$check" "$copy" 2>&1)
  if [ $? -eq 0 ]; then
    echo "FAIL: case $name passed, but it should fail for: $pattern"; fail=1
  elif ! grep -qE -- "$pattern" <<<"$out"; then
    echo "FAIL: case $name did not fail for its rule ($pattern):"; echo "$out" | grep FAIL | head -5; fail=1
  fi
done

[ $fail -eq 0 ] && echo "PASS: the examples pass and every broken copy fails for its rule"
exit $fail
