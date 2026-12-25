# language: fr
# SPDX-License-Identifier: Community-Spec-1.0
# Scénarios de la spécification FPSOT sur les capacités, sur la capacité synthétique « example »
# de examples/. Un scénario par voie de remplacement, l’égalité, le fournisseur manquant, les
# collisions de schéma et de chemin, les deux modes et la déclaration native. Chaque scénario
# porte l’étiquette de la règle qu’il prouve (CAP-901), et la version anglaise tient les mêmes
# étiquettes et les mêmes valeurs citées (TST-032).
Fonctionnalité: Assembler une capacité pour que la construction Quarkus réponde à chaque question de composition

  @CAP-201
  Scénario: Voie 1, l’effacement : tout bean du même type remplace la règle par défaut
    Soit la capacité "example" à la version "1.2.0" avec la règle par défaut "DefaultRenewalEligibility" exposée comme "@DefaultBean"
    Quand l’application de la Ville Exemple déclare le bean "CityEligibility" du type "RenewalEligibility"
    Alors la construction injecte "CityEligibility" et la règle par défaut s’efface

  @CAP-201
  Scénario: Voie 2, la prise de relais : une alternative sélectionnée l’emporte sur deux candidats
    Soit les beans "CityEligibility" et "PatchedEligibility" du type "RenewalEligibility"
    Quand "PatchedEligibility" porte "@Alternative" et "@Priority(2000)"
    Alors la construction injecte "PatchedEligibility"

  @CAP-202
  Scénario: Une égalité fait échouer la construction au lieu de choisir un jar
    Soit les beans "CityEligibility" et "CountyEligibility" du type "RenewalEligibility" sans alternative
    Quand l’application se construit
    Alors la construction échoue avec "AmbiguousResolutionException" et aucun bean n’est choisi par l’ordre du chemin de classes

  @CAP-203
  Scénario: Un fournisseur requis manquant fait échouer la construction
    Soit une application qui injecte "RenewalEligibility" et n’en tient aucun fournisseur
    Quand l’application se construit
    Alors la construction échoue avec "UnsatisfiedResolutionException" avant toute requête

  @CAP-401
  Scénario: Deux capacités gardent deux schémas sur une base de données
    Soit la capacité "example" avec la source de données "example" et le schéma "example"
    Et une seconde capacité synthétique "notice" avec la source de données "notice" et le schéma "notice"
    Quand l’assemblage de référence démarre sur la base de données "city"
    Alors Flyway écrit la table d’historique "flyway_schema_history" une fois dans "example" et une fois dans "notice"

  @CAP-403
  Scénario: Deux capacités gardent deux segments de chemin sous une racine REST
    Soit la ressource "LicenseResource" de "example" avec le chemin "/example/v1/licenses"
    Et la ressource "NoticeResource" de "notice" avec le chemin "/notice/v1/periods"
    Quand l’assemblage fixe "quarkus.rest.path" à "/api"
    Alors les permis répondent à "/api/example/v1/licenses" et les délais à "/api/notice/v1/periods"

  @CAP-501
  Scénario: Le mode intégré appelle le port dans le même processus
    Soit la propriété de construction "fpsot.example.mode" fixée à "embedded"
    Quand l’application appelle le port "LicensePort"
    Alors l’adaptateur local de "fpsot-psc-example-runtime" répond dans le même processus et le même schéma "example"

  @CAP-501
  Scénario: Le mode distant appelle le même port par le réseau
    Soit la propriété de construction "fpsot.example.mode" fixée à "remote"
    Et le client configuré par "quarkus.rest-client.example.url" à "https://licenses.example.net"
    Quand l’application appelle le port "LicensePort"
    Alors l’adaptateur distant de "fpsot-psc-example-client" envoie l’appel avec l’en-tête "Idempotency-Key" sur chaque écriture non idempotente

  @CAP-603
  Scénario: Chaque module déclare sa prise en charge native
    Soit le module "fpsot-psc-example-runtime" avec la propriété "fpsot.native.since" fixée à "1.0.0"
    Et le module "fpsot-psc-example-bom" avec la propriété "fpsot.native" fixée à "jvm-only"
    Quand le flux de publication s’exécute
    Alors il exécute "@QuarkusIntegrationTest" en natif pour "fpsot-psc-example-runtime" et non pour "fpsot-psc-example-bom"
