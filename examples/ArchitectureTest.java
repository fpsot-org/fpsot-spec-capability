// SPDX-License-Identifier: Community-Spec-1.0
// The ArchUnit test of the reference assembly of the synthetic capability "example"
// (fpsot-psc-example-app). It proves the import boundaries of the plain-Java modules (CAP-101),
// the one root package per capability and the absence of cycles between capabilities (CAP-102),
// the typed events under the event package (CAP-409) and the ports that own their transaction
// (CAP-500). A text example read by examples/check-examples.py; the specification repository
// never compiles it.
package org.fpsot.psc.example.app;

import static com.tngtech.archunit.lang.syntax.ArchRuleDefinition.classes;
import static com.tngtech.archunit.lang.syntax.ArchRuleDefinition.noClasses;
import static com.tngtech.archunit.library.modules.syntax.ModuleRuleDefinition.modules;

import com.tngtech.archunit.core.importer.ImportOption;
import com.tngtech.archunit.junit.AnalyzeClasses;
import com.tngtech.archunit.junit.ArchTest;
import com.tngtech.archunit.lang.ArchRule;

@AnalyzeClasses(packages = "org.fpsot.psc", importOptions = ImportOption.DoNotIncludeTests.class)
class ArchitectureTest {

    /** CAP-101: the model, rules and api modules import no framework. */
    @ArchTest
    static final ArchRule plainJavaModulesImportNoFramework = noClasses()
            .that().resideInAnyPackage(
                    "org.fpsot.psc.example.model..",
                    "org.fpsot.psc.example.rules..",
                    "org.fpsot.psc.example.api..")
            .should().dependOnClassesThat()
            .resideInAnyPackage("jakarta..", "io.quarkus..");

    /** CAP-102: each capability is one module, and no two capabilities form a cycle. */
    @ArchTest
    static final ArchRule capabilitiesAreFreeOfCycles = modules()
            .definedByPackages("org.fpsot.psc.(*)..")
            .should().beFreeOfCycles();

    /** CAP-102: another capability reaches this one through its root package and its api only. */
    @ArchTest
    static final ArchRule otherCapabilitiesUseTheApiOnly = noClasses()
            .that().resideOutsideOfPackage("org.fpsot.psc.example..")
            .should().dependOnClassesThat()
            .resideInAnyPackage(
                    "org.fpsot.psc.example.runtime..",
                    "org.fpsot.psc.example.deployment..",
                    "org.fpsot.psc.example.internal..");

    /** CAP-409: every event is a payload class of the capability under its event package. */
    @ArchTest
    static final ArchRule eventsLiveInTheEventPackage = classes()
            .that().haveSimpleNameEndingWith("Event")
            .and().resideInAPackage("org.fpsot.psc.example..")
            .should().resideInAPackage("org.fpsot.psc.example.event");

    /** CAP-500: a port never joins the transaction of its caller. */
    @ArchTest
    static final ArchRule portsOwnTheirTransaction = noClasses()
            .that().resideInAPackage("org.fpsot.psc.example.api..")
            .should().dependOnClassesThat()
            .resideInAPackage("jakarta.transaction..");
}
