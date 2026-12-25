# Changelog

All notable changes to this specification are listed here.
The format follows [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/),
and versions follow [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- What a capability is, CAP-001 to CAP-008: a versioned set of models, rules, contracts and software for one public-sector function, with one id that names the repository, the artifacts, the root package, the configuration prefix, the REST path segment and the database schema; a stable identifier and a testability class per contract rule; the conformance classes `core`, `service` and `deployable`; GovStack alignment stated per capability and never claimed as compliance in embedded mode, with an optional adapter module; the component-level indicators of the Digital Public Goods Standard; the French term « capacité » glossed against « brique » and « solution d'interopérabilité »; no manifest, since Maven POMs and Quarkus extension descriptors alone assemble a capability and the model is documentation data.
- Modules, CAP-100 to CAP-110: one Maven reactor with the suffixes `-model`, `-rules`, `-api`, `-runtime`, `-deployment`, `-client`, `-bom`, `-app` and the optional `-proto` and `-adapter-<name>`; plain-Java modules free of `jakarta.*` and `io.quarkus.*`; one root package per capability with an ArchUnit `modules()` test; a Jandex index for discovery; the required fields of the extension descriptor with `requires-quarkus-core`; the Quarkus capability names `org.fpsot.psc.<id>` and `.<port>`; no shading; `Automatic-Module-Name`; a Dev Service as a SHOULD; no bytecode recorder; one feature `fpsot-psc-<id>`.
- Override, CAP-200 to CAP-208: provider types with a `@DefaultBean` producer; two routes, back-off and take-over with `@Alternative @Priority` or `quarkus.arc.selected-alternatives`; the precedence and the tie that fails the build; the missing provider that fails the build through `ValidationErrorBuildItem`, with a `RUN_TIME` exception; `ServiceLoader` for collection only; `@All` chains with the priority bands; `@IfBuildProperty` for modes and never for a rule; provider and consumer types with the major change on an abstract method; the `QuarkusExtensionTest` of both routes, the tie and the absence.
- Assembly, CAP-300 to CAP-309: one BOM per capability importing `quarkus-bom`; lockstep within a capability and independent SemVer across capabilities on one Quarkus stream; `quarkus-bom` first; the Enforcer rules and the dependency analysis; optional dependencies and `slf4j-api`; the current Quarkus LTS stream with a non-blocking job on the latest release; a platform BOM as a later SHOULD; no Maven 4 before its general availability; the reference assembly; the Quarkiverse conventions and the registry catalog as a SHOULD.
- Collisions, CAP-400 to CAP-410: migrations under `db/migration/<id>/`; one schema, one datasource and one persistence unit per capability; no cross-schema foreign key; no `@ApplicationPath` and `@Path("/<id>")`; one OpenAPI document per capability through `x-smallrye-profile-<id>`; operational endpoints and prefixed names; gRPC on the unified server with port 9000 for the management interface; the prefix `fpsot.<id>.` through one `@ConfigMapping`; `@Identifier` qualifiers; owned event payload classes with `fpsot.<id>.<event>` as the CloudEvents type; transactional observers and one outbox per application.
- Embedded and remote, CAP-500 to CAP-506: ports as remote with owned transactions; the build property `fpsot.<id>.mode`; the client in `-client` with timeouts and host verification; idempotency marks with `Idempotency-Key` and the 400, 422 and 409 answers of the IETF draft; the `-proto` artifact; tests in both modes through a `@TestProfile` and a matrix; embedded means a Quarkus application.
- Packaging, CAP-600 to CAP-609: `fast-jar` by default; the AOT cache as a SHOULD; native as an opt-in with a measured need and full declaration; `fpsot.native.since` or `fpsot.native=jvm-only` per module with the native integration tests in release CI; native metadata through build items or `reachability-metadata.json`; the Mandrel 25 builder pinned by digest with explicit limits; a native build record instead of a reproducibility claim; digest-pinned UBI images with OCI labels, cosign signatures and attestations; probes and shutdown settings for a remote service; dynamic rule engines as JVM only.
- Release and support, CAP-700 to CAP-708: Maven Central with PGP signatures and Sigstore bundles as a SHOULD; an aggregate CycloneDX 1.7 SBOM, provenance from a reusable workflow and a VEX document; reproducible jars; the Quarkus stream of each release and the supported-versions table of `SECURITY.md`; five years of security fixes per major as a conditional SHOULD; the cybersecurity policy of the foundation as an open-source software steward under Regulation (EU) 2024/2847; deprecation over two minor releases; releases from a versioned release file through the Central plugin; the non-commercial Central tier as a SHOULD.
- Documentation, CAP-800 to CAP-807: the README with coordinates, the BOM snippet, the module matrix and both modes; `CHANGELOG.md` with breaking marks; `SECURITY.md`; an Antora module with the configuration reference, the extension points and the alignment statement; `@since` and doclint; `publiccode.yml`; both languages for user-facing documentation and data contracts; the GovStack section order as a SHOULD.
- Conformance, CAP-900 to CAP-904: the suite against the reference assembly on the JVM, natively and in a container; Gherkin scenarios tagged by rule; the composition test with a second synthetic capability; the eight demonstrations of the registry proof of concept before version 1.0; the support matrix as a SHOULD.
- Informative pages: questions for counsel (the steward status and the Article 14 duties, the five-year statement as a commitment, the reach of the Official Languages Act, LiLiQ beside Apache-2.0) and the comparison of the business capability, the packaged business capability, the building block, the interoperability solution and the Public Sector Capability, with the French terms.
- The LinkML model `model/capability.yaml` with `CapabilityDescriptor`, `ModuleEntry`, `ProviderType` and `SupportMatrixRow`, the enumerations `ModuleKind`, `ConformanceClass`, `ModuleStatus`, `TypeKind` and `DeploymentMode`, an unchanged copy of the data types model v0.2.0, the generated JSON Schema and SHACL shapes, two valid and six invalid examples and `model/test-model.sh`.
- `support/quarkus-streams.yaml` with the streams 3.33, 3.40 and 4.0 that the pages name as targets, and 3.14 and 3.34 that the pages cite, and the check that every stream a page names is listed.
- Comparison data in `jurisdictions/` for Canada, Québec and France on the support window, the steward posture, reuse, languages, licenses and catalog metadata, with the acts of the European Union in the international column of the baseline.
- Synthetic examples in `examples/`: the parent POM, the BOM, the runtime POM, the adopter POM, the extension descriptor, the `application.properties`, the ArchUnit test, the override test, the native metadata, a migration, a `publiccode.yml`, a README with the module matrix, the scenarios in English and French, `check-examples.py`, `test-examples.sh` and fifteen broken copies that each fail for their rule.
- The diagrams of the module kinds, the override precedence, the deployment modes and the assembly pipeline, in English and French.
- The how-to guide that takes a body from two capabilities on Maven Central to one application that runs both.
- The `examples` and `model` jobs of the continuous integration.

### To confirm by the proof of concept

The rules below rest on inference from documented building blocks rather than on a composition that someone ran. They keep their keyword while they wait, since version 0.x allows a change, and CAP-903 lists the eight demonstrations that settle them.

- CAP-105: two implementations of one port in one assembly fail the build through the Quarkus capability names `org.fpsot.psc.<id>.<port>`; the exact wording of the duplicate-capability error was not read.
- CAP-203: a condition on `RUN_TIME` configuration is the only case that may fail at startup.
- CAP-306: the platform BOM with its descriptor is worth publishing once two capabilities compose.
- CAP-401 and CAP-402: one schema, one datasource and one persistence unit per capability keep two capabilities apart on one database, and the ban on cross-schema foreign keys costs nothing that a capability needs.
- CAP-403: the current wording of the error on a second `@ApplicationPath` in Quarkus REST.
- CAP-407: the behavior of two `@ConfigMapping` interfaces on one prefix.
- CAP-409 and CAP-410: typed payload classes and one outbox per application suffice; whether the Debezium outbox extension works with a non-default persistence unit.
- CAP-500 to CAP-503: ports designed as remote keep the embedded and the remote mode equal under real models and rules.
- CAP-505: a `@TestProfile` and one reactor suffice to run the reference assembly in both modes.
- CAP-603: the POM properties and the release job give a proof of native support that adopters can read.
- CAP-607: the user id of the UBI 10 OpenJDK runtime image.
- CAP-704: five years of security fixes per major version is a promise the foundation can fund; question 2 for counsel.

### Known gaps

- `jurisdictions/eu.yaml` of the plan does not exist: the comparison format of the documentation specification knows ISO 3166-1 countries only, so the Cyber Resilience Act and the Interoperable Europe Act appear in the international column of `baseline.yaml` and under the countries they frame.
- Unread, marked `[unverified]` on the pages: the definition of the business capability of The Open Group, behind a login wall; the glossary of the analyst firm that coined the packaged business capability; the Québec act on information resources at LégisQuébec; the life cycle page of the Red Hat build of Quarkus; the 4.x Quarkus stream with long-term support planned for March 2027; the French of EUR-Lex for "open-source software steward"; the OQLF preference between « capacité » and « brique ».
- The Wayback Machine copies of the SILL dataset page and of a few other pages are older than the text read; the Quarkus guides, the GovStack pages and the wiki pages were saved on 2026-12-25.
- The `examples` job reads text only; the first `fpsot-psc-*` repository, the registry proof of concept of CAP-903, is where the rules get built for real.

[Unreleased]: https://github.com/fpsot-org/fpsot-spec-capability/commits/main
