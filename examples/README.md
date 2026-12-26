# Examples

Synthetic files of the capability `example` (`fpsot-psc-example`, package `org.fpsot.psc.example`), one per rule that this specification checks.
Every body, address, person and version in them is fictional, and the specification repository never runs Maven or Quarkus on them (CAP-008): `check-examples.py` reads them as text.
The first `fpsot-psc-*` repository is where the rules get built for real.

| File | What it shows | Rules |
|---|---|---|
| `pom-psc-parent.xml` | The reactor root, the Enforcer rules, the dependency analysis, the output timestamp, the Quarkus stream, the module name template; no native property | CAP-100, CAP-107, CAP-303, CAP-305, CAP-603, CAP-702 |
| `pom-bom.xml` | The BOM that imports `quarkus-bom`, manages every module at one version and aligns one third-party version | CAP-300, CAP-301 |
| `pom-runtime.xml` | The runtime module, its extension capability name, its optional integration, its own native property | CAP-101, CAP-105, CAP-304, CAP-603 |
| `pom-adopter.xml` | The application of a body that imports `quarkus-bom` before the capability BOM | CAP-302, CAP-506 |
| `quarkus-extension.yaml` | The extension descriptor with its required fields | CAP-104 |
| `application.properties` | The prefix, the named datasource and persistence unit, the migrations, the OpenAPI profile, the mode, the client, the ports | CAP-400 to CAP-407, CAP-501, CAP-502, CAP-600 to CAP-608 |
| `ArchitectureTest.java` | The ArchUnit test of the reference assembly, with the `@Transactional` check on port implementations | CAP-101, CAP-102, CAP-409, CAP-500 |
| `OverrideTest.java` | The `QuarkusExtensionTest` of the two routes, the tie and the missing provider | CAP-201 to CAP-203, CAP-208 |
| `LocalLicenseAdapter.java` | The local adapter of a port: `REQUIRES_NEW` on every operation, selected by the mode property | CAP-206, CAP-500, CAP-501, CAP-503 |
| `reachability-metadata.json` | Native metadata for a wrapped library | CAP-604 |
| `db/migration/example/V001__license.sql` | A migration in the schema of the capability | CAP-400 to CAP-402 |
| `publiccode.yml` | The catalog metadata of a capability | CAP-805 |
| `features/` | The scenarios in English and French, tagged by rule | CAP-901 |

## Module matrix of the example capability

The README of a capability holds this matrix, generated from the Maven properties of its modules (CAP-603, CAP-800).
The rows below match the properties of the POM fragments of this folder, and `check-examples.py` compares them; the `-parent` POM is the reactor root, not a module, and has no row.

| Kind | Artifact | Status | Native since |
|---|---|---|---|
| runtime | `fpsot-psc-example-runtime` | stable | 1.0.0 |
| bom | `fpsot-psc-example-bom` | stable | JVM only |

## Checks

`python3 -I examples/check-examples.py` runs the checks on this folder, on `spec/`, on `support/quarkus-streams.yaml` and on `examples/features/`.
`bash examples/test-examples.sh` runs it on the repository and on every broken copy under `examples/broken/`, each of which must fail for the rule that its `expect.txt` names.
Install PyYAML with `pip install --require-hashes -r examples/requirements.txt`.
