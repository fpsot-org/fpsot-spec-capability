---
name: fpsot-capability
description: Rules for building, assembling, deploying, releasing and documenting a Public Sector Capability (fpsot-psc-<id>) as plain-Java modules plus Quarkus extension blocks. Use when writing or reviewing the Maven reactor, the BOM, the extension descriptor, the override of a rule, the configuration, the database schema, the REST paths, the embedded or remote mode, the native build, the container image, the release or the documentation of an FPSOT capability, or an application that assembles one.
---

# FPSOT capability

Summary of the FPSOT capability specification. It adds no rules of its own.
The spec text in `spec/` wins on any difference. Each line cites its requirement ID.
The model is `model/capability.yaml` (documentation data, never a build input); the streams are in `support/quarkus-streams.yaml`; `examples/check-examples.py` checks the example files; the comparison data is in `jurisdictions/`.

Each line keeps the strength of its rule: "must" and "must not" are MUST and MUST NOT, "should" and "should not" are SHOULD and SHOULD NOT, "may" is MAY.

The code specification owns the Java, Maven, Quarkus and native idioms (COD-100 to COD-114, COD-200 to COD-213); naming owns the repository kind, packages and artifact ids (NAM-020 to NAM-023); the API, decisions, data models, testing, security, observability and version control specifications own the outcomes that this specification cites. Cite them; never redefine them.

## What a capability is

- A capability is a versioned set of models, rules, contracts and software for exactly one public-sector function, with one lowercase id that names its repository `fpsot-psc-<id>`, its artifacts, its root package `org.fpsot.psc.<id>`, its configuration prefix `fpsot.<id>.`, its REST path segment `/<id>` and its database schema `<id>` (CAP-001).
- Every contract rule carries a stable identifier and a testability class, and every MUST maps to at least one conformance test (CAP-002).
- Declare conformance per class `core`, `service` and `deployable`; `service` includes `core`, `deployable` includes `service` (CAP-003).
- State the GovStack building block you align with and in which mode; never claim GovStack compliance for an embedded deployment (CAP-004); should ship an optional adapter module onto that block's API (CAP-005).
- Meet the DPG Standard indicators: OSI-approved license, documented ownership, run-from-documentation, non-proprietary export (CAP-006).
- French pages write « capacité » and gloss it against « brique » and « solution d'interopérabilité » (CAP-007).
- A build assembles a capability from its POMs and its extension descriptors alone; never require another file, and never let a build read `CapabilityDescriptor` (CAP-008).

## Modules

- One Maven reactor with the suffixes `-model`, `-rules`, `-api`, `-runtime`, `-deployment`, `-client`, `-bom`, `-app`, optional `-proto` and `-adapter-<name>`; short directory names allowed, full artifact ids required (CAP-100).
- `-model`, `-rules` and `-api` import no `jakarta.*` or `io.quarkus.*`; `-runtime` depends only on `quarkus-core`, other runtime artifacts and the plain-Java modules, never on a deployment artifact (CAP-101).
- One root package `org.fpsot.psc.<id>` that no other artifact uses; sub-packages are internal unless listed as API; an ArchUnit `modules()` test in `-app` (CAP-102).
- A plain-Java module that joins bean discovery ships `META-INF/jandex.idx` (or an empty `beans.xml`); never require `quarkus.index-dependency.*` (CAP-103).
- `quarkus-extension.yaml` sets `name`, `description`, `metadata.status`, `guide`, `categories`, `keywords`, `config` with `fpsot.<id>.` and `requires-quarkus-core` (CAP-104).
- `-runtime` provides the Quarkus capability `org.fpsot.psc.<id>`; an adapter provides `org.fpsot.psc.<id>.<port>`; never another capability's name (CAP-105).
- Never shade or relocate a dependency (CAP-106); set `Automatic-Module-Name`, never require the module path (CAP-107).
- Should ship a Dev Service when a block needs an outside service (CAP-108); never use a bytecode recorder in new code, use `ServiceRegistrar` (CAP-109).
- `-deployment` registers exactly one feature, `fpsot-psc-<id>` (CAP-110).

## Override

- Each replaceable rule or port is a provider type in `-rules` or `-api`; the default is a plain class exposed by a `@DefaultBean @ApplicationScoped` producer in `-runtime` (CAP-200).
- Two routes only: route 1, any bean of the same types and qualifiers makes the default step aside; route 2, `@Alternative @Priority` or `quarkus.arc.selected-alternatives` takes over (CAP-201).
- Precedence: the selected alternative with the highest priority, then a single non-default bean, then the default bean with the highest priority; any tie fails the build; never rely on class path order (CAP-202).
- A missing required provider fails the build, through `ValidationErrorBuildItem` when injection does not catch it; only a `RUN_TIME` condition may fail at startup with a `ConfigurationException` (CAP-203).
- Never pick one provider with `ServiceLoader`; collecting all providers ordered by an explicit priority is allowed, with a `ServiceProviderBuildItem` for native (CAP-204).
- Chains are `@All List<T>` ordered by `@Priority`; defaults in the 1000 to 1999 band, adopter rules at 2000 or more (CAP-205).
- Select a mode or implementation with `@IfBuildProperty` on `fpsot.<id>.*`; runtime toggles use `@LookupIfProperty`; never a build property as an override route (CAP-206).
- Classify every public type as provider or consumer in Javadoc and in the compatibility check; an abstract method added to a provider type is a major change, a `default` method may be minor (CAP-207).
- `-deployment` holds a `QuarkusExtensionTest` for both routes, a tie and a missing provider (CAP-208).

## Assembly

- Publish `fpsot-psc-<id>-bom` that imports `io.quarkus:quarkus-bom` at the declared stream, manages every module at one version and overrides no core constraint (CAP-300).
- All modules share one version; capabilities version independently under SemVer and align on one Quarkus stream (CAP-301).
- Adopters import `quarkus-bom` first, then capability BOMs; the earlier import wins, own `dependencyManagement` beats imports (CAP-302).
- Enforcer `requireNoRepositories`, `banDynamicVersions`, `requireReleaseDeps`, `requireUpperBoundDeps`, and `dependency:analyze-only` with `failOnWarning` (CAP-303).
- Optional integrations are `<optional>true</optional>` on runtime and deployment or `conditionalDependencies`; plain-Java modules depend on `slf4j-api` only for logging (CAP-304).
- Target the current Quarkus LTS stream, run a non-blocking job on the latest release, state the floor in `requires-quarkus-core` (CAP-305); should publish a platform BOM with a descriptor once two capabilities compose (CAP-306); never publish with Maven 4 before GA and plugin support, consumer POMs stay at model 4.0.0 (CAP-307).
- Ship a reference assembly `-app` that composes every block and is the target of the tests, never a product (CAP-308); should mirror the Quarkiverse parent conventions and list the extension in the registry catalog (CAP-309).

## Collisions

- Migrations under `db/migration/<id>/`, never at the root (CAP-400); one schema, one datasource and one persistence unit named `<id>`, with the Flyway and Hibernate keys set (CAP-401); no cross-schema foreign key, no shared entity package (CAP-402).
- No `@ApplicationPath`; resources start with `@Path("/<id>")`; the assembly owns `quarkus.rest.path` and `quarkus.http.root-path` (CAP-403).
- Tag operations `x-smallrye-profile-<id>`, set `quarkus.smallrye-openapi.<id>.scan-profiles`, never `mp.openapi.*` for a capability (CAP-404).
- Operational endpoints through `NonApplicationRootPathBuildItem`; health check and metric names start with `<id>` (CAP-405); gRPC sets `quarkus.grpc.server.use-separate-server=false`, management keeps 9000 (CAP-406).
- One `@ConfigMapping` with prefix `fpsot.<id>`, listed in `metadata.config`; never `quarkus.`; no prefix shadows another (CAP-407).
- Beans of a type another capability can expose carry `@Identifier("<id>")` or an owned qualifier; `@Named` only for templates (CAP-408).
- Events are owned payload classes under `org.fpsot.psc.<id>.event`; qualifiers only for sub-channels; externalized name `fpsot.<id>.<event>` as the CloudEvents type (CAP-409); transactional observers documented as needing a transaction; cross-process events through an outbox, at most one per application (CAP-410).

## Embedded and remote

- Every port operation owns its transaction; never `MANDATORY` or `SUPPORTS`; side effects for other processes go through the outbox (CAP-500).
- The mode is the build property `fpsot.<id>.mode`, `embedded` by default or `remote`, through `@IfBuildProperty` (CAP-501).
- The remote adapter lives in `-client`, wraps `@RegisterRestClient(configKey = "<id>")`, sets `connect-timeout` and `read-timeout`, never disables `verify-host` in production (CAP-502).
- Mark each operation idempotent or not; retries, timeouts and circuit breakers only on idempotent ones; non-idempotent writes carry `Idempotency-Key` with 400, 422 and 409 (CAP-503).
- gRPC contracts ship as a `-proto` artifact with one package per capability, consumed through `scan-for-proto` (CAP-504).
- The reference assembly tests both modes through a `@TestProfile` and a CI matrix with `fail-fast: false` (CAP-505); embedded means a Quarkus application that adds the blocks, never a foreign host (CAP-506).

## Packaging

- `fast-jar` by default, `uber-jar` only for a single file, never `mutable-jar` in production (CAP-600); should enable the AOT cache inside the image build (CAP-601).
- Native is an opt-in per deployment, justified by a measured need, and only when every module declares native support (CAP-602).
- Every module declares `fpsot.native.since` or `fpsot.native=jvm-only`; release CI runs `@QuarkusIntegrationTest` natively for modules that claim support; the README matrix comes from those properties (CAP-603).
- Native registration through build items or `reachability-metadata.json` under `META-INF/native-image/<groupId>/<artifactId>/`; no legacy `*-config.json`; agent output reviewed, never applied blindly (CAP-604).
- Mandrel 25 builder pinned by digest, `native-image-xmx` and `--parallelism` set, `march=compatibility` for distributed binaries (CAP-605).
- Publish a native build record (builder digest, `native-image.args`, build output JSON, embedded SBOM, provenance); never claim a reproducible native build (CAP-606).
- UBI base pinned by digest, non-root user, `org.opencontainers.image.*` labels, cosign signature by digest and attestation, one native build per architecture (CAP-607).
- A remote service exposes the SmallRye Health probes, sets `quarkus.shutdown.timeout` and `delay`, runs as non-root (CAP-608); a dynamic rule engine makes the assembly `jvm-only` (CAP-609).

## Release and support

- Maven Central only, with complete POMs, `-sources`, `-javadoc`, PGP signatures and checksums; should add `.sigstore.json` bundles (CAP-700).
- Each release ships an aggregate CycloneDX 1.7 SBOM, provenance from a reusable workflow and a VEX document (CAP-701); jars are reproducible with `project.build.outputTimestamp` and `artifact:compare`, and the `fast-jar` should be verified per stream (CAP-702).
- Each release names its Quarkus stream from `support/quarkus-streams.yaml`; full support ends no later than that stream; `SECURITY.md` carries the table (CAP-703); should give security fixes on the latest minor of each major for five years, conditional on adopters tracking the current LTS (CAP-704).
- FPSOT publishes a verifiable cybersecurity policy as an open-source software steward under Regulation (EU) 2024/2847, with contact, advisories and VEX, and no CE marking (CAP-705).
- Deprecated API carries `@Deprecated(since, forRemoval = true)` and a replacement; removal no sooner than two minors after the last minor that has it (CAP-706).
- Releases start from a versioned release file and publish through the Central plugin with `waitUntil=published` (CAP-707); the foundation should state its non-commercial Central tier and request the exemption at a threshold (CAP-708).

## Documentation

- README with coordinates, the BOM import after `quarkus-bom`, a module matrix generated from the native properties, and getting started for both modes (CAP-800); `CHANGELOG.md` in Keep a Changelog form with breaking marks (CAP-801); `SECURITY.md` with the supported versions, a contact and the disclosure process (CAP-802).
- An Antora `docs/` module with the generated configuration reference, the extension points with every provider type, the GovStack alignment statement, the override routes and the embedded statement (CAP-803).
- `@since` on every public type; doclint on and `failOnWarnings` true (CAP-804); `publiccode.yml` with `softwareType: library`, a maintenance type and `en` and `fr` (CAP-805).
- User-facing documentation and data contracts in English and French; source code not required in both (CAP-806); should follow the GovStack section order (CAP-807).

## Conformance

- The suite runs against the reference assembly with `@QuarkusIntegrationTest` on the JVM, adds a native run per module that claims it and a container run for `deployable` (CAP-900).
- Scenarios are Gherkin, tagged by rule id, reported per requirement (CAP-901); a composition test with a second synthetic capability proves no collision on schema, path, prefix, bean type or capability name (CAP-902).
- Before 1.0, the registry proof of concept demonstrates two capabilities in one assembly, both override routes, a tie, one port in both modes, two schemas, two OpenAPI documents, the BOM order, a native build and the suite passing (CAP-903); results should feed a published support matrix (CAP-904).
