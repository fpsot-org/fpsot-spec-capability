# Jurisdictions

Comparison data per jurisdiction.
The format is defined by the FPSOT documentation specification (fpsot-spec-doc), in `model/jurisdiction.yaml`.

- `baseline.yaml` lists the topics, and one row per compared requirement with its international baseline and FPSOT default. The international column draws on the Quarkus and Maven documentation and on the frameworks of GovStack and the European Union.
- `ca.yaml` holds Canada (the federal standards on APIs, the guide on publishing open source code and the enterprise architecture framework), `ca/qc.yaml` holds Québec (the free-software framework, LiLiQ and the act on information resources, marked to be verified), and `fr.yaml` holds France (the SILL and the use of `publiccode.yml`).

The topics are the support window of a release, the posture of the foundation under the Cyber Resilience Act, the reuse of existing solutions, the languages of the documentation and the contracts, and the licenses that a public body may use.
These are the legal and policy points that the pages keep out of their rules: CAP-704 states a window and CAP-705 a verifiable policy, CAP-806 a language rule, and the pages cite the jurisdiction data for the law behind each one; whether the foundation is an open-source software steward under the Cyber Resilience Act stays question 1 for counsel.
The acts of the European Union, the Cyber Resilience Act with its articles and dates and the Interoperable Europe Act, appear in the international column of `baseline.yaml`: the comparison format knows ISO 3166-1 countries only, so the Union has no file of its own.
A row whose source nobody read, such as the Québec act at LégisQuébec, says "To be verified" and rests on a secondary source only.

The continuous integration writes the comparison pages under `docs/modules/<lang>/pages/jurisdictions/`.
Do not edit those pages by hand.
