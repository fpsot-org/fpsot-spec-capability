# Terms needed

Entries in the format of `termbase/terms.yaml` of fpsot-spec-writing, for a pull request to the term base.
The pages of this specification write these terms in plain text for now, and will use the term attributes once the term base has them.
French forms marked "to confirm" have no record that the writer could check in the Grand dictionnaire terminologique (GDT) of the Office québécois de la langue française or in TERMIUM Plus.
The term base already holds *adapter*, *provider adapter*, *rule provider*, *jurisdiction profile*, *deploying body*, *conformance class*, *long-term support*, *reproducible build*, *trusted publishing* and *repository*, which these pages reuse.
The term base entry `extension` means a clock extension (« prolongation », CAS-063); the pages therefore write "Quarkus extension" in plain text and ask for a distinct id below.

## Decisions for the project lead (provisional French forms)

1. **capability → « capacité »**, the unit of this specification: a versioned set of models, rules, contracts and software for one public-sector function (CAP-001). « Capacité du secteur public » for Public Sector Capability, « PSC » kept as the acronym in both languages. Public-sector French also says « brique » (GovStack, CEF) and « solution d'interopérabilité » (Regulation (EU) 2024/903); CAP-007 asks the French pages to gloss the term against both. The OQLF preference between « capacité » and « brique » for this sense was not checked. **Decision for the project lead**: « capacité » as proposed, or « brique ».
2. **capability id → « identifiant de capacité »**, the lowercase id that names the repository, the root package, the configuration prefix, the REST path segment and the schema (CAP-001). To confirm.
3. **block → « bloc »**, one Quarkus extension or plain-Java module of a capability that an adopter takes or leaves (CAP-100). To confirm.
4. **Quarkus extension → « extension Quarkus »**, kept distinct from the term base entry `extension` (a clock extension, « prolongation »). The pages write it in plain text; the proposed id is `quarkus-extension`. To confirm.
   **extension capability name → « nom de capacité d'extension »**, the feature that a Quarkus extension declares in `quarkus-extension.yaml` and that the `extension-descriptor` goal provides, such as `org.fpsot.psc.<id>` (CAP-105, CAP-902); always written in full, since it is not a capability in the FPSOT sense. Proposed id `extension-capability-name`. To confirm.
5. **port → « port »**, a Java interface of the `-api` module that a local adapter and a remote adapter both implement (CAP-500). To confirm; the GDT entry for the software sense was not checked.
6. **provider type → « type fournisseur »** and **consumer type → « type consommateur »**, the two classes of every public type: one an adopter implements, one an adopter only calls (CAP-207). After the OSGi notions of provider and consumer; to confirm.
7. **assembly → « assemblage »**, the Quarkus application that an adopter builds from the blocks of one or more capabilities (CAP-302), and **reference assembly → « assemblage de référence »**, the `-app` module that composes every block of a capability for its tests (CAP-308). To confirm.
8. **deployment mode → « mode de déploiement »**, `embedded` or `remote`, selected by the build property `fpsot.<id>.mode` (CAP-501). The pages write « mode intégré » and « mode distant » for the two values. To confirm.
9. **override route → « voie de remplacement »**, one of the two ways an adopter replaces a default: back-off (« effacement ») and take-over (« prise de relais ») (CAP-201). To confirm.
10. **outbox → « boîte d'envoi »**, the table through which an event leaves the process (CAP-410, CAP-500). After the usual rendering of *outbox* in messaging; to confirm.
11. **open-source software steward → « gestionnaire de logiciels libres »**, the legal person of Article 3(14) of Regulation (EU) 2024/2847 that sustains free and open-source products without being their manufacturer; named only in informative text and in question 1 for counsel, never in a rule (CAP-705). The French of EUR-Lex for this term was not read; **to verify at EUR-Lex before the term-base PR**.
12. **Abbreviations beyond call 31, proposed by the writer.** The pages expand these in plain text on each page: *BOM* (bill of materials, « nomenclature (BOM) » then « BOM », feminine), *PSC* (Public Sector Capability), *VEX* (Vulnerability Exploitability eXchange), *CRA* (Cyber Resilience Act, written as « règlement sur la cyberrésilience »), *PGP* (Pretty Good Privacy), *AOT* (ahead-of-time). The project lead decides whether each one joins the term base as an abbreviation.
13. **French renderings chosen in translation, which the project lead may change**: « flux Quarkus » (Quarkus stream), « chemin de classes » (class path), « source de données » (datasource), « unité de persistance » (persistence unit), « empreinte » (digest), « compte rendu de construction » (build record), « matrice de soutien » (support matrix), « liste des types fournisseurs » (list of provider types, in place of "extension points"), « preuve de concept » (proof of concept), « suite de conformité » (conformance suite), « enregistreur de bytecode » (bytecode recorder), « ombrager » (shade), « bean de réserve » (reserve bean), « Mécanisme pour l'interconnexion en Europe » (Connecting Europe Facility), « règlement pour une Europe interopérable » (Interoperable Europe Act). CAP-001 in French reads « pour une seule fonction du secteur public », since « fonction publique » would mean the civil service. The comparison page renders packaged business capability as « capacité d'affaires conditionnée », a coinage; the alternative is « capacité d'affaires prête à l'emploi ». **Decision for the project lead** on that rendering.

```yaml
  - id: capability
    kind: term
    en: {full: "capability", definition: "A versioned set of models, rules, contracts and software for exactly one public-sector function, identified by one id, delivered as libraries first and adoptable in parts."}
    fr: {full: "capacité", definition: "Ensemble versionné de modèles, de règles, de contrats et de logiciels pour exactement une fonction du secteur public, identifié par un seul identifiant, livré d’abord comme bibliothèques et adoptable par parties."}
    source: {name: "FPSOT capability specification, CAP-001; French form to confirm, see decision 1", url: "https://github.com/fpsot-org/fpsot-spec-capability", checked: "2026-12-24"}
  - id: capability-id
    kind: term
    en: {full: "capability id", definition: "The lowercase identifier of a capability, which names its repository, its artifacts, its root package, its configuration prefix, its REST path segment and its database schema."}
    fr: {full: "identifiant de capacité", definition: "Identifiant en minuscules d’une capacité, qui nomme son dépôt, ses artefacts, son paquet racine, son préfixe de configuration, son segment de chemin REST et son schéma de base de données."}
    source: {name: "FPSOT capability specification, CAP-001; French form to confirm, see decision 2", url: "https://github.com/fpsot-org/fpsot-spec-capability", checked: "2026-12-24"}
  - id: block
    kind: term
    en: {full: "block", definition: "One module of a capability, a Quarkus extension or a plain-Java module, that an adopter takes or leaves on its own."}
    fr: {full: "bloc", definition: "Module d’une capacité, extension Quarkus ou module Java ordinaire, qu’un adoptant prend ou laisse séparément."}
    source: {name: "FPSOT capability specification, CAP-100; French form to confirm, see decision 3", url: "https://github.com/fpsot-org/fpsot-spec-capability", checked: "2026-12-24"}
  - id: quarkus-extension
    kind: term
    en: {full: "Quarkus extension", definition: "A runtime module and a deployment module that Quarkus wires into an application at build time; distinct from a clock extension."}
    fr: {full: "extension Quarkus", definition: "Module d’exécution et module de déploiement que Quarkus intègre à une application au moment de la construction; distincte d’une prolongation de décompte."}
    source: {name: "FPSOT capability specification, CAP-100, after COD-201; distinct from the term extension of CAS-063; see decision 4", url: "https://github.com/fpsot-org/fpsot-spec-capability", checked: "2026-12-24"}
  - id: port
    kind: term
    en: {full: "port", definition: "A Java interface of the api module of a capability that a local adapter and a remote adapter both implement, each operation owning its transaction."}
    fr: {full: "port", definition: "Interface Java du module api d’une capacité qu’un adaptateur local et un adaptateur distant implémentent tous deux, chaque opération possédant sa transaction."}
    source: {name: "FPSOT capability specification, CAP-500; French form to confirm, see decision 5", url: "https://github.com/fpsot-org/fpsot-spec-capability", checked: "2026-12-24"}
  - id: provider-type
    kind: term
    en: {full: "provider type", definition: "A public type of a capability that an adopter implements, such as a rule interface, a port or an SPI; an abstract method added to it is a major change."}
    fr: {full: "type fournisseur", definition: "Type public d’une capacité qu’un adoptant implémente, comme une interface de règle, un port ou une SPI; une méthode abstraite qui s’y ajoute est un changement majeur."}
    source: {name: "FPSOT capability specification, CAP-207; after the OSGi provider and consumer notions; see decision 6", url: "https://github.com/fpsot-org/fpsot-spec-capability", checked: "2026-12-24"}
  - id: consumer-type
    kind: term
    en: {full: "consumer type", definition: "A public type of a capability that an adopter only calls."}
    fr: {full: "type consommateur", definition: "Type public d’une capacité qu’un adoptant ne fait qu’appeler."}
    source: {name: "FPSOT capability specification, CAP-207; see decision 6", url: "https://github.com/fpsot-org/fpsot-spec-capability", checked: "2026-12-24"}
  - id: assembly
    kind: term
    en: {full: "assembly", definition: "The Quarkus application that an adopter builds from the blocks of one or more capabilities, whose build answers every question of composition."}
    fr: {full: "assemblage", definition: "Application Quarkus qu’un adoptant construit à partir des blocs d’une ou de plusieurs capacités, et dont la construction répond à chaque question de composition."}
    source: {name: "FPSOT capability specification, CAP-302; French form to confirm, see decision 7", url: "https://github.com/fpsot-org/fpsot-spec-capability", checked: "2026-12-24"}
  - id: reference-assembly
    kind: term
    en: {full: "reference assembly", definition: "The app module of a capability, which composes every block of the capability and is the target of its conformance and integration tests, never a product."}
    fr: {full: "assemblage de référence", definition: "Module app d’une capacité, qui compose chaque bloc de la capacité et sert de cible à ses tests de conformité et d’intégration, jamais un produit."}
    source: {name: "FPSOT capability specification, CAP-308; see decision 7", url: "https://github.com/fpsot-org/fpsot-spec-capability", checked: "2026-12-24"}
  - id: deployment-mode
    kind: term
    en: {full: "deployment mode", definition: "Whether a capability runs inside the Quarkus application of a body, embedded, or as a separate service that the application calls over the network, remote; fixed per assembly by a build property."}
    fr: {full: "mode de déploiement", definition: "Façon dont une capacité s’exécute : dans l’application Quarkus d’un organisme, en mode intégré, ou comme service distinct que l’application appelle par le réseau, en mode distant; fixé par assemblage par une propriété de construction."}
    source: {name: "FPSOT capability specification, CAP-501; see decision 8", url: "https://github.com/fpsot-org/fpsot-spec-capability", checked: "2026-12-24"}
  - id: override-route
    kind: term
    en: {full: "override route", definition: "One of the two ways an adopter replaces a default of a capability: any bean of the same type makes the default back off, or a selected alternative with a priority takes over."}
    fr: {full: "voie de remplacement", definition: "L’une des deux façons dont un adoptant remplace une valeur par défaut d’une capacité : tout bean du même type fait s’effacer la valeur par défaut, ou une alternative sélectionnée avec une priorité l’emporte."}
    source: {name: "FPSOT capability specification, CAP-201; see decision 9", url: "https://github.com/fpsot-org/fpsot-spec-capability", checked: "2026-12-24"}
  - id: outbox
    kind: term
    en: {full: "outbox", definition: "A table written in the transaction of a port operation, from which an event leaves the process; at most one per application."}
    fr: {full: "boîte d’envoi", definition: "Table écrite dans la transaction d’une opération de port, d’où un événement quitte le processus; au plus une par application."}
    source: {name: "FPSOT capability specification, CAP-410 and CAP-500; see decision 10", url: "https://github.com/fpsot-org/fpsot-spec-capability", checked: "2026-12-24"}
  - id: extension-capability-name
    kind: term
    en: {full: "extension capability name", definition: "The feature that a Quarkus extension declares in quarkus-extension.yaml and provides through the extension-descriptor goal, such as org.fpsot.psc.example; one provider per name in an application, or the build fails. Not a capability in the FPSOT sense."}
    fr: {full: "nom de capacité d’extension", definition: "Fonctionnalité qu’une extension Quarkus déclare dans quarkus-extension.yaml et fournit par le but extension-descriptor, comme org.fpsot.psc.example; un fournisseur par nom dans une application, sinon la construction échoue. Pas une capacité au sens de la FPSOT."}
    source: {name: "FPSOT capability specification, CAP-105; after the Quarkus capabilities guide; see decision 4", url: "https://github.com/fpsot-org/fpsot-spec-capability", checked: "2026-12-25"}
  - id: open-source-software-steward
    kind: term
    en: {full: "open-source software steward", definition: "A legal person, other than a manufacturer, that provides sustained support for free and open-source software products intended for commercial activities, under Article 3 of Regulation (EU) 2024/2847."}
    fr: {full: "gestionnaire de logiciels libres", definition: "Personne morale, autre qu’un fabricant, qui soutient de façon durable des produits logiciels libres destinés à des activités commerciales, selon l’article 3 du règlement (UE) 2024/2847."}
    source: {name: "Regulation (EU) 2024/2847, Article 3(14); the French of EUR-Lex to verify, see decision 11", url: "https://eur-lex.europa.eu/eli/reg/2024/2847/oj/eng", checked: "2026-12-24"}
```
