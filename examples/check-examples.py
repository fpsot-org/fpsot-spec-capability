# SPDX-License-Identifier: Apache-2.0
"""Checks the example files of the FPSOT capability specification.

Usage: python3 -I examples/check-examples.py [ROOT]

ROOT is the repository root, by default the parent of this folder. The check reads examples/,
spec/en/, spec/fr/ and support/quarkus-streams.yaml. It needs the Python standard library and
PyYAML (examples/requirements.txt). It never runs Maven or Quarkus: the examples are text, and the
first fpsot-psc-* repository is where the rules get built for real (CAP-008).

Every failure names the rule it breaks. The checks:

- Parsing: every pom-*.xml is XML, quarkus-extension.yaml and publiccode.yml are YAML,
  reachability-metadata.json is JSON, application.properties is a properties file.
- POMs: no <repositories> (CAP-303); the parent runs the Enforcer rules requireNoRepositories,
  banDynamicVersions, requireReleaseDeps and requireUpperBoundDeps and dependency:analyze-only
  with failOnWarning (CAP-303); the reactor lists the required module kinds and only known suffixes,
  with -parent as its root (CAP-100); every module POM declares fpsot.native.since or
  fpsot.native=jvm-only, never both, and the parent declares neither, since Maven properties
  inherit (CAP-603); the Automatic-Module-Name of each module resolves to a dotted name (CAP-107);
  no POM reads the capability descriptor (CAP-008); no -SNAPSHOT version (CAP-700);
  project.build.outputTimestamp is set (CAP-702, COD-109).
- BOM: imports io.quarkus.platform:quarkus-bom or io.quarkus:quarkus-bom, manages every module of
  the reactor at ${project.version}, may manage third-party artifacts, overrides no io.quarkus
  artifact (CAP-300, CAP-301).
- Adopter: quarkus-bom is imported before any fpsot-psc-*-bom (CAP-302).
- Runtime: depends on io.quarkus:quarkus-core, on no *-deployment artifact (CAP-101), provides the
  extension capability name org.fpsot.psc.<id> (CAP-105), marks its health integration optional
  (CAP-304).
- Descriptor: name, description, metadata.status in the four values, guide, categories, keywords,
  config listing fpsot.<id>. and requires-quarkus-core; no native field (CAP-104, CAP-603).
- Properties: no key under fpsot.<id>. holds the segment quarkus (CAP-407); the datasource, the
  persistence unit and the schema are all <id> (CAP-401); the Flyway locations are set and live
  under db/migration/<id>, never at the root (CAP-400, CAP-401); the OpenAPI profile is <id>
  (CAP-404); the mode is embedded or remote (CAP-501); the client sets its timeouts and never
  disables verify-host in %prod (CAP-502); gRPC uses the unified server when a gRPC key exists
  (CAP-406).
- Java: no @ApplicationPath, and every @Path on a resource starts with /<id> (CAP-403);
  OverrideTest holds a QuarkusExtensionTest with setExpectedException (CAP-208); a class that
  implements a port carries @Transactional(TxType.REQUIRES_NEW) and no other transaction type, and
  ArchitectureTest checks that value (CAP-500); a port adapter is selected by @IfBuildProperty on
  fpsot.<id>.mode (CAP-501).
- SQL: every migration sits under db/migration/<id>/ and references no table of another schema
  (CAP-400, CAP-402).
- Native metadata: reflection entries only, no legacy file keys (CAP-604).
- README matrix: each row of the module matrix matches the native property of its POM (CAP-800).
- publiccode.yml of the example: softwareType library, maintenance type, en and fr (CAP-805).
- Streams: every Quarkus stream that a page of spec/ names is listed in
  support/quarkus-streams.yaml (CAP-703).
- Features: the English and French feature files carry the same tags in the same order, each tag
  is a rule of spec/en/, and the scenario counts match (CAP-901).
"""
import json
import pathlib
import re
import sys
import xml.etree.ElementTree as ET

import yaml

CAPABILITY_ID = "example"
NS = {"m": "http://maven.apache.org/POM/4.0.0"}
REQUIRED_KINDS = ["model", "rules", "api", "runtime", "deployment", "client", "bom", "app"]
SUFFIX = re.compile(r"^fpsot-psc-[a-z][a-z0-9-]*-(model|rules|api|runtime|deployment|client|bom|app|proto|adapter-[a-z0-9-]+|parent)$")
MODULE_NAME = re.compile(r"^[a-z][a-z0-9]*(\.[a-z][a-z0-9]*)*$")
FORBIDDEN_TX = re.compile(r"@Transactional\s*\(\s*(?:value\s*=\s*)?(?:Transactional\.)?(?:TxType\.)?(REQUIRED|MANDATORY|SUPPORTS|NOT_SUPPORTED|NEVER)\b")
STATUS_VALUES = {"stable", "preview", "experimental", "deprecated"}
ENFORCER_RULES = ["requireNoRepositories", "banDynamicVersions", "requireReleaseDeps", "requireUpperBoundDeps"]

failures = []


def fail(message):
    failures.append(message)


def tag(name):
    return f"{{{NS['m']}}}{name}"


def text(element, path):
    found = element.find(path, NS)
    return found.text.strip() if found is not None and found.text else None


def read_xml(path):
    try:
        return ET.parse(path).getroot()
    except ET.ParseError as error:
        fail(f"{path.name} is not well-formed XML: {error}")
        return None


def read_yaml(path):
    try:
        with open(path, encoding="utf-8") as handle:
            return yaml.safe_load(handle)
    except yaml.YAMLError as error:
        fail(f"{path.name} is not YAML: {error}")
        return None


def read_properties(path):
    props = {}
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            props[key.strip()] = value.strip()
    return props


def check_pom_common(path, root):
    if root.find("m:repositories", NS) is not None or root.find("m:pluginRepositories", NS) is not None:
        fail(f"{path.name} declares repositories, which requireNoRepositories forbids (CAP-303)")
    artifact = text(root, "m:artifactId")
    version = text(root, "m:version") or text(root, "m:parent/m:version") or ""
    if version.endswith("-SNAPSHOT"):
        fail(f"{path.name} has the snapshot version {version}; a release never carries -SNAPSHOT (CAP-700)")
    raw = path.read_text(encoding="utf-8")
    if "capability.yaml" in raw or "CapabilityDescriptor" in raw or "capability.schema.json" in raw:
        fail(f"{path.name} reads the capability descriptor: a build assembles a capability from POMs and extension descriptors alone (CAP-008)")
    if artifact and artifact.startswith("fpsot-psc-"):
        if not SUFFIX.match(artifact):
            fail(f"{path.name}: the artifact id {artifact} carries no fixed module suffix (CAP-100)")
        props = root.find("m:properties", NS)
        since = text(props, "m:fpsot.native.since") if props is not None else None
        native = text(props, "m:fpsot.native") if props is not None else None
        if artifact.endswith("-parent"):
            if since is not None or native is not None:
                fail(f"{path.name}: the parent POM declares a native property, which every module would inherit without a test (CAP-603)")
        elif since is None and native is None:
            fail(f"{path.name}: the module {artifact} declares neither fpsot.native.since nor fpsot.native=jvm-only (CAP-603)")
        elif since is not None and native is not None:
            fail(f"{path.name}: the module {artifact} declares both fpsot.native.since and fpsot.native (CAP-603)")
        elif native is not None and native != "jvm-only":
            fail(f"{path.name}: fpsot.native must be jvm-only, not {native} (CAP-603)")
    return artifact


def module_name_template(parent):
    found = [e.text.strip() for e in parent.iter(tag("Automatic-Module-Name")) if e.text]
    return found[0] if found else None


def check_module_name(path, root, artifact, template):
    if template is None:
        fail("pom-psc-parent.xml sets no Automatic-Module-Name (CAP-107)")
        return
    props = root.find("m:properties", NS)
    short = text(props, "m:fpsot.module") if props is not None else None
    name = template.replace("${project.artifactId}", artifact)
    if short:
        name = name.replace("${fpsot.module}", short)
    if "${" in name:
        fail(f"{path.name}: the module {artifact} sets no fpsot.module, so its Automatic-Module-Name {name} stays unresolved (CAP-107)")
    elif not MODULE_NAME.match(name):
        fail(f"{path.name}: the Automatic-Module-Name {name} of {artifact} is not a dotted module name; a hyphen is not legal there (CAP-107)")


def check_parent(path, root):
    props = root.find("m:properties", NS)
    if props is None or text(props, "m:project.build.outputTimestamp") is None:
        fail(f"{path.name} sets no project.build.outputTimestamp; jars must be reproducible (CAP-702)")
    modules = reactor_modules(root)
    for kind in REQUIRED_KINDS:
        if kind not in modules:
            fail(f"{path.name}: the reactor lacks the required module kind {kind} (CAP-100)")
    plugins = {text(p, "m:artifactId"): p for p in root.findall("m:build/m:plugins/m:plugin", NS)}
    enforcer = plugins.get("maven-enforcer-plugin")
    if enforcer is None:
        fail(f"{path.name} runs no maven-enforcer-plugin (CAP-303)")
    else:
        rules = enforcer.find("m:executions/m:execution/m:configuration/m:rules", NS)
        present = {child.tag.replace(tag(""), "") for child in rules} if rules is not None else set()
        for rule in ENFORCER_RULES:
            if rule not in present:
                fail(f"{path.name}: the Enforcer rule {rule} is missing (CAP-303)")
    dependency = plugins.get("maven-dependency-plugin")
    if dependency is None:
        fail(f"{path.name} runs no maven-dependency-plugin (CAP-303)")
    else:
        goals = [g.text for g in dependency.findall("m:executions/m:execution/m:goals/m:goal", NS)]
        warn = text(dependency, "m:executions/m:execution/m:configuration/m:failOnWarning")
        if "analyze-only" not in goals or warn != "true":
            fail(f"{path.name}: dependency:analyze-only with failOnWarning=true is missing (CAP-303)")


def managed(root):
    return root.findall("m:dependencyManagement/m:dependencies/m:dependency", NS)


def reactor_modules(parent):
    return [m.text.strip() for m in parent.findall("m:modules/m:module", NS) if m.text]


def check_bom(path, root, reactor):
    deps = managed(root)
    imports = [d for d in deps if text(d, "m:scope") == "import"]
    core = [d for d in imports if text(d, "m:artifactId") == "quarkus-bom" and text(d, "m:groupId") in ("io.quarkus", "io.quarkus.platform")]
    if not core:
        fail(f"{path.name} imports no io.quarkus:quarkus-bom (CAP-300)")
    seen = set()
    for dep in deps:
        if text(dep, "m:scope") == "import":
            continue
        group, artifact, version = text(dep, "m:groupId"), text(dep, "m:artifactId") or "", text(dep, "m:version")
        if group and group.startswith("io.quarkus"):
            fail(f"{path.name} manages {group}:{artifact}, a constraint of the core that a capability BOM never overrides (CAP-300)")
        elif artifact.startswith("fpsot-psc-"):
            seen.add(artifact)
            if not artifact.startswith(f"fpsot-psc-{CAPABILITY_ID}-"):
                fail(f"{path.name} manages {artifact}, a module of another capability (CAP-300)")
            elif version != "${project.version}":
                fail(f"{path.name} manages {artifact} at {version}; every module shares one version (CAP-301)")
        # Any other entry is a third-party artifact that aligns a transitive version (CAP-300).
    for module in reactor:
        if module == "bom":
            continue
        artifact = f"fpsot-psc-{CAPABILITY_ID}-{module}"
        if artifact not in seen:
            fail(f"{path.name} manages not the module {artifact} of the reactor; the BOM manages every module (CAP-300)")


def check_adopter(path, root):
    order = [(text(d, "m:groupId"), text(d, "m:artifactId")) for d in managed(root) if text(d, "m:scope") == "import"]
    core_index = next((i for i, (g, a) in enumerate(order) if a == "quarkus-bom" and g in ("io.quarkus", "io.quarkus.platform")), None)
    for i, (_, artifact) in enumerate(order):
        if artifact and artifact.startswith("fpsot-psc-") and artifact.endswith("-bom"):
            if core_index is None or i < core_index:
                fail(f"{path.name} imports {artifact} before quarkus-bom; the earlier import wins, so the core comes first (CAP-302)")


def check_runtime(path, root):
    deps = root.findall("m:dependencies/m:dependency", NS)
    coords = {(text(d, "m:groupId"), text(d, "m:artifactId")): d for d in deps}
    if ("io.quarkus", "quarkus-core") not in coords:
        fail(f"{path.name} depends not on io.quarkus:quarkus-core (CAP-101)")
    for (group, artifact), dep in coords.items():
        if artifact and artifact.endswith("-deployment"):
            fail(f"{path.name} depends on the deployment artifact {artifact}; the runtime never does (CAP-101)")
        if artifact == "quarkus-smallrye-health" and text(dep, "m:optional") != "true":
            fail(f"{path.name}: the health integration {artifact} is not optional (CAP-304)")
    provides = [p.text.strip() for p in root.iter(tag("provides")) if p.text]
    if f"org.fpsot.psc.{CAPABILITY_ID}" not in provides:
        fail(f"{path.name} provides not the extension capability name org.fpsot.psc.{CAPABILITY_ID} (CAP-105)")
    for name in provides:
        if name.startswith("org.fpsot.psc.") and not name.startswith(f"org.fpsot.psc.{CAPABILITY_ID}"):
            fail(f"{path.name} provides {name}, a capability name of another capability (CAP-105)")


def check_descriptor(path):
    data = read_yaml(path)
    if not isinstance(data, dict):
        return
    meta = data.get("metadata") or {}
    for key in ("name", "description"):
        if not data.get(key):
            fail(f"{path.name} lacks {key} (CAP-104)")
    for key in ("status", "guide", "categories", "keywords", "config", "requires-quarkus-core"):
        if key not in meta:
            fail(f"{path.name} lacks metadata.{key} (CAP-104)")
    if meta.get("status") not in STATUS_VALUES:
        fail(f"{path.name}: metadata.status {meta.get('status')} is not one of {sorted(STATUS_VALUES)} (CAP-104)")
    if f"fpsot.{CAPABILITY_ID}." not in (meta.get("config") or []):
        fail(f"{path.name}: metadata.config lists not the prefix fpsot.{CAPABILITY_ID}. (CAP-104, CAP-407)")
    for key in meta:
        if "native" in key:
            fail(f"{path.name} carries the field metadata.{key}; native support is a Maven property, not a descriptor field (CAP-603)")


def check_properties(path):
    props = read_properties(path)
    cid = CAPABILITY_ID
    for key in props:
        bare = key.split(".", 1)[1] if key.startswith("%") else key
        if bare.startswith(f"fpsot.{cid}.") and "quarkus" in bare.split("."):
            fail(f"{path.name}: the key {key} puts a quarkus segment under the fpsot.{cid}. mapping (CAP-407)")
        if bare.startswith("fpsot.") and not bare.startswith(f"fpsot.{cid}."):
            fail(f"{path.name}: the key {key} is not under the prefix fpsot.{cid}. (CAP-407)")
    for key, want in {
        f"quarkus.hibernate-orm.{cid}.datasource": cid,
        f"quarkus.hibernate-orm.{cid}.database.default-schema": cid,
        f"quarkus.flyway.{cid}.schemas": cid,
    }.items():
        if props.get(key) != want:
            fail(f"{path.name}: {key} must be {want} (CAP-401)")
    if f"quarkus.flyway.{cid}.locations" not in props:
        fail(f"{path.name}: quarkus.flyway.{cid}.locations is not set (CAP-401)")
    for key, value in props.items():
        if ".flyway." in key and key.endswith(".locations"):
            locations = [v.strip().removeprefix("classpath:").strip("/") for v in value.split(",")]
            for location in locations:
                if location == "db/migration":
                    fail(f"{path.name}: {key} names the default root db/migration (CAP-400)")
                elif not location.startswith(f"db/migration/{cid}"):
                    fail(f"{path.name}: {key} names {location} instead of db/migration/{cid} (CAP-400)")
    if props.get(f"quarkus.smallrye-openapi.{cid}.scan-profiles") != cid:
        fail(f"{path.name}: quarkus.smallrye-openapi.{cid}.scan-profiles must be {cid} (CAP-404)")
    mode = props.get(f"fpsot.{cid}.mode")
    if mode not in ("embedded", "remote"):
        fail(f"{path.name}: fpsot.{cid}.mode must be embedded or remote, not {mode} (CAP-501)")
    if any(k.startswith("quarkus.grpc.") for k in props) and props.get("quarkus.grpc.server.use-separate-server") != "false":
        fail(f"{path.name}: a gRPC capability sets quarkus.grpc.server.use-separate-server=false (CAP-406)")
    for key in (f"quarkus.rest-client.{cid}.connect-timeout", f"quarkus.rest-client.{cid}.read-timeout"):
        if key not in props:
            fail(f"{path.name}: the remote adapter sets {key} (CAP-502)")
    if props.get(f"%prod.quarkus.rest-client.{cid}.verify-host") == "false":
        fail(f"{path.name}: verify-host is disabled in production (CAP-502)")


def check_java(folder):
    mode_selected = False
    for path in sorted(folder.glob("*.java")):
        source = path.read_text(encoding="utf-8")
        if "@ApplicationPath" in source:
            fail(f"{path.name} declares @ApplicationPath; the assembly owns the REST root (CAP-403)")
        for match in re.finditer(r'@Path\("([^"]*)"\)', source):
            if not match.group(1).startswith(f"/{CAPABILITY_ID}"):
                fail(f"{path.name}: the path {match.group(1)} starts not with /{CAPABILITY_ID} (CAP-403)")
        for match in FORBIDDEN_TX.finditer(source):
            fail(f"{path.name} uses @Transactional({match.group(1)}); a port operation opens its own transaction with REQUIRES_NEW (CAP-500)")
        if re.search(r"implements\s+\w*Port\b", source):
            if "@Transactional(TxType.REQUIRES_NEW)" not in source and "@Transactional(Transactional.TxType.REQUIRES_NEW)" not in source:
                fail(f"{path.name} implements a port without @Transactional(TxType.REQUIRES_NEW); a bare @Transactional joins the transaction of the caller (CAP-500)")
            if re.search(r'@IfBuildProperty\(\s*name\s*=\s*"fpsot\.' + CAPABILITY_ID + r'\.mode"', source):
                mode_selected = True
    if not mode_selected:
        fail(f"no Java example selects a port adapter with @IfBuildProperty on fpsot.{CAPABILITY_ID}.mode (CAP-501)")
    override = folder / "OverrideTest.java"
    if override.exists():
        source = override.read_text(encoding="utf-8")
        for needle in ("QuarkusExtensionTest", "setExpectedException", "@DefaultBean", "@Alternative"):
            if needle not in source:
                fail(f"OverrideTest.java lacks {needle}; the test proves both routes, the tie and the missing provider (CAP-208)")
        if "@IfBuildProperty" in source:
            fail("OverrideTest.java puts a build property on a rule; a build property selects a mode, never a rule (CAP-206)")
    architecture = folder / "ArchitectureTest.java"
    if architecture.exists():
        source = architecture.read_text(encoding="utf-8")
        if "REQUIRES_NEW" not in source or "Transactional" not in source:
            fail("ArchitectureTest.java checks not the @Transactional value of the port implementations (CAP-500)")


def check_sql(folder):
    root = folder / "db" / "migration"
    for path in sorted(root.rglob("*.sql")):
        relative = path.relative_to(root)
        if len(relative.parts) < 2 or relative.parts[0] != CAPABILITY_ID:
            fail(f"{path.relative_to(folder)} sits not under db/migration/{CAPABILITY_ID}/ (CAP-400)")
        for match in re.finditer(r"REFERENCES\s+([A-Za-z_][A-Za-z0-9_]*)\.", path.read_text(encoding="utf-8")):
            if match.group(1) != CAPABILITY_ID:
                fail(f"{path.relative_to(folder)} references a table of the schema {match.group(1)}; no foreign key crosses capabilities (CAP-402)")


def check_metadata(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        fail(f"{path.name} is not JSON: {error}")
        return
    if not isinstance(data.get("reflection"), list):
        fail(f"{path.name} holds no reflection list (CAP-604)")
    for key in data:
        if key.endswith("-config") or key in ("reflect", "proxy", "serialization-config"):
            fail(f"{path.name} holds the legacy key {key}; only reachability-metadata.json is accepted (CAP-604)")


def check_matrix(folder, native_by_artifact):
    readme = folder / "README.md"
    rows = re.findall(r"^\|\s*(\w+)\s*\|\s*`([^`]+)`\s*\|\s*(\w+)\s*\|\s*([^|]+?)\s*\|$", readme.read_text(encoding="utf-8"), re.M)
    if not rows:
        fail("examples/README.md holds no module matrix (CAP-800)")
    for _, artifact, _, native in rows:
        want = native_by_artifact.get(artifact)
        if want is None:
            fail(f"examples/README.md lists {artifact}, which no POM of examples/ declares (CAP-800)")
        elif want != native:
            fail(f"examples/README.md gives {artifact} the native value {native}, but its POM says {want} (CAP-603, CAP-800)")


def check_publiccode(path):
    data = read_yaml(path)
    if not isinstance(data, dict):
        return
    if data.get("softwareType") != "library":
        fail(f"{path.name}: softwareType must be library for a capability (CAP-805)")
    if not (data.get("maintenance") or {}).get("type"):
        fail(f"{path.name}: maintenance/type is missing (CAP-805)")
    languages = (data.get("localisation") or {}).get("availableLanguages") or []
    if "en" not in languages or "fr" not in languages:
        fail(f"{path.name}: availableLanguages must hold en and fr (CAP-805)")


def check_streams(root):
    data = read_yaml(root / "support" / "quarkus-streams.yaml")
    listed = {str(s.get("stream")) for s in (data or {}).get("streams") or []}
    for page in sorted((root / "spec").rglob("*.adoc")):
        if page.name.startswith("_") or page.name == "glossary.adoc":
            continue
        for match in re.finditer(r"Quarkus\s+(\d+\.\d+)\b", page.read_text(encoding="utf-8")):
            stream = match.group(1)
            if stream not in listed:
                fail(f"{page.relative_to(root)} names Quarkus {stream}, which support/quarkus-streams.yaml does not list (CAP-703)")


def feature_tags(path):
    tags, scenarios = [], 0
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped.startswith("@"):
            tags.extend(stripped.split())
        elif stripped.startswith(("Scenario:", "Scénario:")):
            scenarios += 1
    return tags, scenarios


def check_features(root):
    en, fr = root / "examples/features/en/capability.feature", root / "examples/features/fr/capability.feature"
    en_tags, en_count = feature_tags(en)
    fr_tags, fr_count = feature_tags(fr)
    if en_tags != fr_tags:
        fail(f"the feature files carry different tags: en {en_tags} and fr {fr_tags} (CAP-901, TST-032)")
    if en_count != fr_count:
        fail(f"the feature files hold {en_count} and {fr_count} scenarios (CAP-901)")
    if en_count != len(en_tags):
        fail(f"the English feature file holds {en_count} scenarios and {len(en_tags)} tags; each scenario carries one rule tag (CAP-901)")
    defined = set()
    for page in (root / "spec" / "en").glob("*.adoc"):
        defined.update(re.findall(r"^\[\[(CAP-\d{3})\]\]", page.read_text(encoding="utf-8"), re.M))
    for tag_ in en_tags:
        if tag_.lstrip("@") not in defined:
            fail(f"the tag {tag_} names no rule of spec/en/ (CAP-901)")


def main():
    root = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent
    folder = root / "examples"
    native_by_artifact = {}
    parent = read_xml(folder / "pom-psc-parent.xml")
    reactor = reactor_modules(parent) if parent is not None else []
    template = module_name_template(parent) if parent is not None else None
    for path in sorted(folder.glob("pom-*.xml")):
        pom = read_xml(path)
        if pom is None:
            continue
        artifact = check_pom_common(path, pom)
        if artifact and artifact.startswith("fpsot-psc-") and not artifact.endswith("-parent"):
            props = pom.find("m:properties", NS)
            since = text(props, "m:fpsot.native.since") if props is not None else None
            native_by_artifact[artifact] = since if since else "JVM only"
            check_module_name(path, pom, artifact, template)
        if path.name == "pom-psc-parent.xml":
            check_parent(path, pom)
        elif path.name == "pom-bom.xml":
            check_bom(path, pom, reactor)
        elif path.name == "pom-adopter.xml":
            check_adopter(path, pom)
        elif path.name == "pom-runtime.xml":
            check_runtime(path, pom)
    check_descriptor(folder / "quarkus-extension.yaml")
    check_properties(folder / "application.properties")
    check_java(folder)
    check_sql(folder)
    check_metadata(folder / "reachability-metadata.json")
    check_matrix(folder, native_by_artifact)
    check_publiccode(folder / "publiccode.yml")
    check_streams(root)
    check_features(root)
    for message in failures:
        print(f"FAIL: {message}")
    if failures:
        return 1
    print("ok: the examples, the streams and the features pass the checks of the capability specification")
    return 0


if __name__ == "__main__":
    sys.exit(main())
