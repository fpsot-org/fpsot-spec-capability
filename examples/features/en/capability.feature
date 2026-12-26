# language: en
# SPDX-License-Identifier: Community-Spec-1.0
# Scenarios of the FPSOT capability specification, on the synthetic capability "example" of
# examples/. One scenario per override route, the tie, the missing provider, the schema and path
# collisions, the two modes and the native declaration. Each scenario carries the tag of the rule
# it proves (CAP-901), and the French version holds the same tags and the same quoted values
# (TST-032).
Feature: Assemble a capability so that the Quarkus build answers every question of composition

  @CAP-201
  Scenario: Route 1, back-off: any bean of the same type replaces the default rule
    Given the capability "example" at release "1.2.0" with the default rule "DefaultRenewalEligibility" exposed as a "@DefaultBean"
    When the application of the Example City declares the bean "CityEligibility" of the type "RenewalEligibility"
    Then the build injects "CityEligibility" and the default steps aside

  @CAP-201
  Scenario: Route 2, take-over: a selected alternative wins over two candidates
    Given the beans "CityEligibility" and "PatchedEligibility" of the type "RenewalEligibility"
    When "PatchedEligibility" carries "@Alternative" and "@Priority(2000)"
    Then the build injects "PatchedEligibility"

  @CAP-202
  Scenario: A tie fails the build instead of picking a jar
    Given the beans "CityEligibility" and "CountyEligibility" of the type "RenewalEligibility" with no alternative
    When the application builds
    Then the build fails with "AmbiguousResolutionException" and no bean is picked by class path order

  @CAP-203
  Scenario: A missing required provider fails the build
    Given an application that injects "RenewalEligibility" and holds no provider of it
    When the application builds
    Then the build fails with "UnsatisfiedResolutionException" before any request

  @CAP-401
  Scenario: Two capabilities keep two schemas on one database
    Given the capability "example" with the datasource "example" and the schema "example"
    And a second synthetic capability "notice" with the datasource "notice" and the schema "notice"
    When the reference assembly starts against the database "city"
    Then Flyway writes the history table "flyway_schema_history" once in "example" and once in "notice"

  @CAP-403
  Scenario: Two capabilities keep two path segments under one REST root
    Given the resource "LicenseResource" of "example" with the path "/example/v1/licenses"
    And the resource "NoticeResource" of "notice" with the path "/notice/v1/periods"
    When the assembly sets "quarkus.rest.path" to "/api"
    Then the licenses answer at "/api/example/v1/licenses" and the periods at "/api/notice/v1/periods"

  @CAP-501
  Scenario: Embedded mode calls the port in the same process
    Given the build property "fpsot.example.mode" set to "embedded"
    When the application calls the port "LicensePort"
    Then the local adapter of "fpsot-psc-example-runtime" answers in the same process and the same schema "example"

  @CAP-501
  Scenario: Remote mode calls the same port over the network
    Given the build property "fpsot.example.mode" set to "remote"
    And the client configured by "quarkus.rest-client.example.url" as "https://licenses.example.net"
    When the application calls the port "LicensePort"
    Then the remote adapter of "fpsot-psc-example-client" sends the call with the header "Idempotency-Key" on each non-idempotent write

  @CAP-603
  Scenario: Every module declares its native support
    Given the module "fpsot-psc-example-runtime" with the property "fpsot.native.since" set to "1.0.0"
    And the module "fpsot-psc-example-bom" with the property "fpsot.native" set to "jvm-only"
    When the release workflow runs
    Then it runs "@QuarkusIntegrationTest" natively for "fpsot-psc-example-runtime" and not for "fpsot-psc-example-bom"
