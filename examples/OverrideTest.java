// SPDX-License-Identifier: Community-Spec-1.0
// The shape of the QuarkusExtensionTest that the deployment module of the synthetic capability
// "example" holds (CAP-208): an override by each route (CAP-201), a tie that fails the build
// (CAP-202) and a missing provider that fails the build (CAP-203). Each case is one test class,
// since QuarkusExtensionTest builds one application per class. A text example read by
// examples/check-examples.py; the specification repository never compiles it. The mode of CAP-501
// never appears here: a build property selects a port adapter (examples/LocalLicenseAdapter.java),
// never a rule (CAP-206).
package org.fpsot.psc.example.deployment;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.fail;

import io.quarkus.arc.DefaultBean;
import io.quarkus.test.QuarkusExtensionTest;
import jakarta.annotation.Priority;
import jakarta.enterprise.context.ApplicationScoped;
import jakarta.enterprise.context.Dependent;
import jakarta.enterprise.inject.Alternative;
import jakarta.enterprise.inject.Produces;
import jakarta.inject.Inject;
import org.fpsot.psc.example.rules.RenewalEligibility;
import org.jboss.shrinkwrap.api.ShrinkWrap;
import org.jboss.shrinkwrap.api.spec.JavaArchive;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.RegisterExtension;

/** Route 1 of CAP-201: any bean of the same type makes the @DefaultBean producer step aside. */
class OverrideByBackOffTest {

    @RegisterExtension
    static final QuarkusExtensionTest test = new QuarkusExtensionTest()
            .withApplicationRoot((JavaArchive jar) -> jar
                    .addClasses(DefaultEligibilityProducer.class, CityEligibility.class));

    @Inject
    RenewalEligibility eligibility;

    @Test
    void theAdopterBeanWins() {
        assertEquals(CityEligibility.class, eligibility.getClass());
    }
}

/** Route 2 of CAP-201: an @Alternative with a @Priority takes over two candidates. */
class OverrideByTakeOverTest {

    @RegisterExtension
    static final QuarkusExtensionTest test = new QuarkusExtensionTest()
            .withApplicationRoot((JavaArchive jar) -> jar
                    .addClasses(DefaultEligibilityProducer.class, CityEligibility.class, PatchedEligibility.class));

    @Inject
    RenewalEligibility eligibility;

    @Test
    void theSelectedAlternativeWins() {
        assertEquals(PatchedEligibility.class, eligibility.getClass());
    }
}

/** CAP-202: two plain beans of one type are a tie, and a tie fails the build. */
class TieFailsTheBuildTest {

    @RegisterExtension
    static final QuarkusExtensionTest test = new QuarkusExtensionTest()
            .withApplicationRoot((JavaArchive jar) -> jar
                    .addClasses(DefaultEligibilityProducer.class, CityEligibility.class, CountyEligibility.class))
            .setExpectedException(jakarta.enterprise.inject.AmbiguousResolutionException.class);

    @Test
    void neverRuns() {
        fail("the build must fail before this test runs");
    }
}

/** CAP-203: a required provider that is absent fails the build, not the first request. */
class MissingProviderFailsTheBuildTest {

    @RegisterExtension
    static final QuarkusExtensionTest test = new QuarkusExtensionTest()
            .withApplicationRoot((JavaArchive jar) -> jar
                    .addClasses(ConsumerOfEligibility.class))
            .setExpectedException(jakarta.enterprise.inject.UnsatisfiedResolutionException.class);

    @Test
    void neverRuns() {
        fail("the build must fail before this test runs");
    }
}

/** The producer of the capability, as the runtime module declares it (CAP-200). */
@Dependent
class DefaultEligibilityProducer {

    @Produces
    @DefaultBean
    @ApplicationScoped
    RenewalEligibility renewalEligibility() {
        return new org.fpsot.psc.example.rules.DefaultRenewalEligibility();
    }
}

/** The rule of a fictional city, route 1. */
@ApplicationScoped
class CityEligibility implements RenewalEligibility {
    @Override
    public boolean eligible(org.fpsot.psc.example.model.License license) {
        return license.yearsHeld() >= 1;
    }
}

/** A second plain bean, which makes a tie with CityEligibility. */
@ApplicationScoped
class CountyEligibility implements RenewalEligibility {
    @Override
    public boolean eligible(org.fpsot.psc.example.model.License license) {
        return license.yearsHeld() >= 2;
    }
}

/** A local patch, route 2: the priority sits in the application band of CAP-205. */
@Alternative
@Priority(2000)
@ApplicationScoped
class PatchedEligibility implements RenewalEligibility {
    @Override
    public boolean eligible(org.fpsot.psc.example.model.License license) {
        return true;
    }
}

/** A bean that needs the provider; without any provider the build fails. */
@ApplicationScoped
class ConsumerOfEligibility {
    private final RenewalEligibility eligibility;

    /** Constructor injection, with a package-private constructor (COD-204). */
    ConsumerOfEligibility(RenewalEligibility eligibility) {
        this.eligibility = eligibility;
    }
}
