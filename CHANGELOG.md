# Changelog

All notable changes to this specification are listed here.
The format follows [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/),
and versions follow [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.1] - 2026-12-30

### Fixed

- The page list of the index gives the rule ranges that the pages hold, such as CAP-100 to CAP-110 instead of CAP-100 to CAP-115.
- The index cites code v0.1.2, and the index and CAP-407 say that the code specification points here since that version.
- CAP-105 and the index: an extension capability name comes from `<capabilities><provides>` of the `extension-descriptor` goal, written as `provides-capabilities`, and is not the feature of an extension; the note quotes the duplicate-provider and duplicate-feature messages.
- CAP-502 cites API-080 for the transport of the remote client, instead of SEC-040, which is the reporting channel for vulnerabilities.
- CAP-203: the note names `ValidationPhaseBuildItem.ValidationErrorBuildItem`, the `Unsatisfied dependency for type` error, the order that the registry proof of concept observed, and `ConfigValidationException` with `SRCFG00050` for an unknown key; the Javadoc of `ConfigurationException` is now read.
- CAP-403 quotes the Quarkus REST error `More than one Application class:` instead of a RESTEasy Classic text that Quarkus 3.40 does not hold, and names `quarkus.rest.fail-on-duplicate`.
- CAP-404 says that named OpenAPI documents exist since Quarkus 3.31, and that SmallRye OpenAPI 4.3.5 writes OpenAPI 3.1.0, not 3.2; `support/quarkus-streams.yaml` lists 3.31.
- CAP-206 says that `enableIfMissing` defaults to `false`, so the adapter of the default mode declares `enableIfMissing = true`.
- CAP-200 and CAP-406 carry a note on Quarkus 4.0: `@DefaultBean` deprecated for `@Reserve` with `@Priority`, and the separate gRPC server and its property removed.
- CAP-606 no longer says that Mandrel 25.0.4.0 added an embedded SBOM: the registry proof of concept found no such option in Mandrel 25.0.5.1, and the CycloneDX file of the build stands in.
- Examples: `LocalLicenseAdapter.java` and the consumer bean of `OverrideTest.java` use constructor injection under COD-204; `pom-psc-parent.xml` adds a `bannedDependencies` execution for deployment artifacts under COD-201; `application.properties` sets `%prod.quarkus.flyway.example.clean-disabled=true` and the OCI labels `version` and `revision`.

### To confirm in v0.2.0

These findings would change a rule, so this patch only marks them in a note.

- CAP-203: whether the rule keeps `ValidationErrorBuildItem`, and how it treats the `ConfigValidationException` of SmallRye Config.
- CAP-403: whether the rule also forbids a concrete `Application` subclass without `@ApplicationPath`.
- CAP-606: the embedded SBOM that the rule requires in the build record.

## [0.1.0] - 2026-12-26

### Added

- What a capability is, CAP-001 to CAP-008: a versioned set of models, rules, contracts and software for one public-sector function, with one id that names the repository, the artifacts, the root package, the configuration prefix, the REST path segment and the database schema; a stable identifier and a testability class per contract rule; the conformance classes `core`, `service` and `deployable`; GovStack alignment stated per capability and never claimed as compliance in embedded mode, with an optional adapter module; the component-level indicators of the Digital Public Goods Standard; the French term « capacité » glossed against « brique » and « solution d'interopérabilité »; no manifest, since Maven POMs and Quarkus extension descriptors alone assemble a capability and the model is documentation data.
- Modules, CAP-100 to CAP-110: one Maven reactor with the suffixes `-model`, `-rules`, `-api`, `-runtime`, `-deployment`, `-client`, `-bom`, `-app` and the optional `-proto` and `-adapter-<name>`; plain-Java modules free of `jakarta.*` and `io.quarkus.*`; the `-parent` POM as the reactor root; one root package per capability with an ArchUnit `modules()` test; a Jandex index for discovery; the required fields of the extension descriptor with `requires-quarkus-core`; the extension capability names `org.fpsot.psc.<id>` and `.<port>`; no shading; a dotted `Automatic-Module-Name`; a Dev Service as a SHOULD; no bytecode recorder; one feature `fpsot-psc-<id>`.
- Override, CAP-200 to CAP-208: provider types with a `@DefaultBean` producer; two routes, back-off and take-over with `@Alternative @Priority` or `quarkus.arc.selected-alternatives`; the precedence and the tie that fails the build; the missing provider that fails the build through `ValidationErrorBuildItem`, with a `RUN_TIME` exception; `ServiceLoader` for collection only; `@All` chains ordered by `@Priority`, higher first, with defaults at 1000 and adopter rules on either side; `@IfBuildProperty` for modes and never for a rule; provider and consumer types with the major change on an abstract method; the `QuarkusExtensionTest` of both routes, the tie and the absence.
- Assembly, CAP-300 to CAP-309: one BOM per capability importing `quarkus-bom`; lockstep within a capability and independent SemVer across capabilities on one Quarkus stream; `quarkus-bom` first; the Enforcer rules and the dependency analysis; optional dependencies and logging under COD-213; the current Quarkus LTS stream with a non-blocking job on the latest release; a platform BOM as a later SHOULD; no Maven 4 before its general availability; the reference assembly; the Quarkiverse conventions and the registry catalog as a SHOULD.
- Collisions, CAP-400 to CAP-410: migrations under `db/migration/<id>/`; one schema, one datasource and one persistence unit per capability; no cross-schema foreign key; no `@ApplicationPath`, the base path `/<id>` of API-019 and `@Path("/<id>/v<major>")`; one OpenAPI document per capability through `x-smallrye-profile-<id>`, served at `/<id>/v<major>/openapi` under API-022; operational endpoints, `fpsot.<id>.` metrics and health checks that carry the id; gRPC on the unified server with port 9000 for the management interface; the prefix `fpsot.<id>.` through one `@ConfigMapping` for the capability's own settings, with the `quarkus.*` properties of the extensions it relies on set in the reference assembly; `@Identifier` qualifiers; owned event payload classes with `fpsot.<id>.<event>` as the CloudEvents type; transactional observers and one outbox per application.
- Embedded and remote, CAP-500 to CAP-508: ports as remote, each operation in its own transaction with `TxType.REQUIRES_NEW`; the build property `fpsot.<id>.mode`; the client in `-client` with timeouts and host verification; idempotency marks, `@Timeout` and `@CircuitBreaker` on every call, `@Retry` only on idempotent operations, `Idempotency-Key` with the 400, 422 and 409 answers of the IETF draft; the `-proto` artifact; tests in both modes through a `@TestProfile` and a matrix; embedded means a Quarkus application; what an assembly holds in remote mode and the service assembly modelled on the `-app`; every contract event through the outbox in both modes.
- Packaging, CAP-600 to CAP-609: `fast-jar` by default; the AOT cache as a SHOULD; native as an opt-in with a measured need and full declaration; exactly one of `fpsot.native.since` or `fpsot.native=jvm-only` in each module POM, never inherited, with the native integration tests in release CI; `reachability-metadata.json` under the group and artifact path, with the native registration of COD-207; `march=compatibility` for distributed binaries, with the builder of COD-209; a native build record instead of a reproducibility claim; digest-pinned UBI images with OCI labels, cosign signatures and attestations; probes and shutdown settings for a remote service; dynamic rule engines only with rules fixed at build time under DEC-003, JVM only unless the engine compiles rules at build time.
- Release and support, CAP-700 to CAP-708: Maven Central with a PGP signature on every file, no snapshot, and Sigstore bundles as a SHOULD; an aggregate CycloneDX 1.7 SBOM, provenance from a reusable workflow and a VEX document; reproducible jars under COD-022 and COD-109 with the `fast-jar` verified per stream; the Quarkus stream of each release and the supported-versions table of `SECURITY.md`; five years of security fixes per major as a SHOULD, conditional on the adopter; the verifiable cybersecurity and vulnerability-handling policy of the foundation under SEC-040 to SEC-046 and SEC-060 to SEC-064, with the steward question left to counsel; deprecation over two minor releases; releases from a versioned release file through the Central plugin; the Central tier for open-source projects as a SHOULD.
- Documentation, CAP-800 to CAP-807: the README with coordinates, the BOM snippet, the module matrix and both modes; `CHANGELOG.md` with breaking marks; `SECURITY.md`; an Antora module with the configuration reference, the list of provider types and the alignment statement; `@since` and doclint; `publiccode.yml`; both languages for user-facing documentation and data contracts; the GovStack section order as a SHOULD.
- Conformance, CAP-900 to CAP-904: plain tests for `core` and the suite against the reference assembly on the JVM, natively and in a container for the other classes; Gherkin scenarios tagged by rule; the composition test with a second synthetic capability; the eight demonstrations of the registry proof of concept before version 1.0; the support matrix as a SHOULD.
- Informative pages: questions for counsel (the steward status, the CE marking, the Central tier and the Article 14 duties, the five-year statement as a commitment, the reach of the Official Languages Act, LiLiQ beside Apache-2.0) and the comparison of the business capability, the packaged business capability, the building block, the interoperability solution and the Public Sector Capability, with the French terms.
- The LinkML model `model/capability.yaml` with `CapabilityDescriptor`, `ModuleEntry`, `ProviderType` and `SupportMatrixRow`, the enumerations `ModuleKind`, `ConformanceClass`, `ModuleStatus`, `TypeKind` and `DeploymentMode`, an `exactly_one_of` constraint on the native values of a module, an unchanged copy of the data types model v0.2.0, the generated JSON Schema and SHACL shapes, two valid and eight invalid examples and `model/test-model.sh`.
- `support/quarkus-streams.yaml` with the streams 3.33, 3.40 and 4.0 that the pages name as targets, and 3.14 and 3.34 that the pages cite, and the check that every stream a page names is listed.
- Comparison data in `jurisdictions/` for Canada, Québec and France on the support window, the posture under the Cyber Resilience Act with its articles and application dates, reuse, languages, licenses and catalog metadata, with the acts of the European Union in the international column of the baseline.
- Synthetic examples in `examples/`: the parent POM, the BOM, the runtime POM, the adopter POM, the extension descriptor, the `application.properties`, the ArchUnit test with its `@Transactional` check, the override test, the local port adapter, the native metadata, a migration, a `publiccode.yml`, a README with the module matrix, the scenarios in English and French, `check-examples.py`, `test-examples.sh` and twenty broken copies that each fail for their rule.
- The diagrams of the module kinds, the override precedence, the deployment modes and the assembly pipeline, in English and French.
- The how-to guide that takes a body from two capabilities on Maven Central to one application that runs both.
- The `examples` and `model` jobs of the continuous integration.

### To confirm by the proof of concept

The rules below rest on inference from documented building blocks rather than on a composition that someone ran. They keep their keyword while they wait, since version 0.x allows a change, and CAP-903 lists the eight demonstrations that settle them.

- CAP-105: two implementations of one port in one assembly fail the build through the extension capability names `org.fpsot.psc.<id>.<port>`; the exact wording of the duplicate-capability error was not read.
- CAP-203: a condition on `RUN_TIME` configuration is the only case that may fail at startup.
- CAP-205: the order of an `@All` list by `@Priority`, higher first, and the bands that leave both sides of the defaults to an adopter.
- CAP-306: the platform BOM with its descriptor is worth publishing once two capabilities compose.
- CAP-401 and CAP-402: one schema, one datasource and one persistence unit per capability keep two capabilities apart on one database, and the ban on cross-schema foreign keys costs nothing that a capability needs.
- CAP-403: the current wording of the error on a second `@ApplicationPath` in Quarkus REST.
- CAP-407: the behavior of two `@ConfigMapping` interfaces on one prefix.
- CAP-409 and CAP-410: typed payload classes and one outbox per application suffice; whether the Debezium outbox extension works with a non-default persistence unit.
- CAP-500 to CAP-503: ports designed as remote, each operation in a `REQUIRES_NEW` transaction, keep the embedded and the remote mode equal under real models and rules.
- CAP-505: a `@TestProfile` and one reactor suffice to run the reference assembly in both modes.
- CAP-506: embedded means a Quarkus application that adds the blocks, and no foreign host can take them.
- CAP-507 and CAP-508: a remote assembly without `-runtime` and every contract event through the outbox keep the two modes equal.
- CAP-602: native allowed only when every module of the assembly declares support.
- CAP-603: the POM properties and the release job give a proof of native support that adopters can read.
- CAP-607: the user id of the UBI 10 OpenJDK runtime image.
- CAP-704: five years of security fixes per major version is a promise the foundation can fund; question 2 for counsel.
- CAP-902: which of the five collisions the build catches and which only the first start catches; the configuration prefix collision rests on SmallRye Config validation that nobody read for two mappings.

### Known gaps

- Code specification v0.1.2, pending: COD-203 puts the keys of a Quarkus extension under `quarkus.<extension>`; CAP-407 keeps a capability's own settings under `fpsot.<id>.`, since a capability is not a general-purpose extension, and the code specification will point at CAP-407 for capabilities; its overridable-rules page becomes a pointer to CAP-200 to CAP-208 in the same patch.
- CAP-004 forbids a GovStack compliance claim in embedded mode only, where the plan said no claim at all: a remote-mode deployment comes closer, and the alignment statement says how close; a compliance claim would still need the GovStack test harness, which no rule asks for.
- Not carried from the research, for a later version: keeping Jackson types out of the public API of a capability, since Quarkus 4 moves to Jackson 3 and its package rename; file or ConfigMap configuration rather than the Kubernetes API-server config source for a remote deployment; the documentation controls DO-06.01 and DO-07.01 of the OpenSSF baseline.
- `jurisdictions/eu.yaml` of the plan does not exist: the comparison format of the documentation specification knows ISO 3166-1 countries only, so the Cyber Resilience Act and the Interoperable Europe Act appear in the international column of `baseline.yaml` and under the countries they frame.
- Unread, marked `[unverified]` on the pages: the definition of the business capability of The Open Group, behind a login wall; the glossary of the analyst firm that coined the packaged business capability; the Québec act on information resources at LégisQuébec; the life cycle page of the Red Hat build of Quarkus; the 4.x Quarkus stream with long-term support planned for March 2027; the French of EUR-Lex for "open-source software steward"; the OQLF preference between « capacité » and « brique »; Article 13(8) of the Cyber Resilience Act, read through recital 60 only; whether two Quarkus extensions with one feature name fail the build; the Javadoc of `ConfigurationException`; the category list of `quarkus-extension.yaml`.
- The Wayback Machine copies of the SILL dataset page and of a few other pages are older than the text read; the Quarkus guides, the GovStack pages and the wiki pages were saved on 2026-12-25.
- The `examples` job reads text only; the first `fpsot-psc-*` repository, the registry proof of concept of CAP-903, is where the rules get built for real.

[Unreleased]: https://github.com/fpsot-org/fpsot-spec-capability/compare/v0.1.1...HEAD
[0.1.1]: https://github.com/fpsot-org/fpsot-spec-capability/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/fpsot-org/fpsot-spec-capability/releases/tag/v0.1.0
