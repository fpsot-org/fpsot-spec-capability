// SPDX-License-Identifier: Community-Spec-1.0
// The local adapter of the port LicensePort in the runtime module of the synthetic capability
// "example". It opens its own transaction on every operation (CAP-500), so that the port behaves
// the same whether a caller runs in the same process or behind a network, and the build property
// fpsot.example.mode enables it in embedded mode only (CAP-501, CAP-206): the remote adapter of the
// client module takes its place in remote mode. A text example read by examples/check-examples.py;
// the specification repository never compiles it.
package org.fpsot.psc.example.runtime;

import io.quarkus.arc.properties.IfBuildProperty;
import jakarta.enterprise.context.ApplicationScoped;
import jakarta.transaction.Transactional;
import jakarta.transaction.Transactional.TxType;
import org.fpsot.psc.example.api.LicensePort;
import org.fpsot.psc.example.api.LicenseView;
import org.fpsot.psc.example.model.License;
import org.fpsot.psc.example.rules.RenewalEligibility;

/** The in-process implementation of the port, present only when the mode is embedded. */
@ApplicationScoped
@IfBuildProperty(name = "fpsot.example.mode", stringValue = "embedded", enableIfMissing = true)
@Transactional(TxType.REQUIRES_NEW)
class LocalLicenseAdapter implements LicensePort {

    private final LicenseRepository licenses;
    private final RenewalEligibility eligibility;

    /** Constructor injection, with a package-private constructor (COD-204). */
    LocalLicenseAdapter(LicenseRepository licenses, RenewalEligibility eligibility) {
        this.licenses = licenses;
        this.eligibility = eligibility;
    }

    /** Idempotent: reading the same license twice gives the same view. */
    @Override
    public LicenseView find(String licenseId) {
        return LicenseView.of(licenses.findById(licenseId));
    }

    /**
     * Not idempotent: a renewal changes the license, so a remote caller sends an Idempotency-Key
     * (CAP-503). The event of the contract leaves through the outbox in both modes (CAP-508).
     */
    @Override
    public LicenseView renew(String licenseId) {
        License license = licenses.findById(licenseId);
        if (!eligibility.eligible(license)) {
            throw new IllegalStateException("license " + licenseId + " is not eligible for renewal");
        }
        License renewed = licenses.persist(license.renewed());
        licenses.outbox(new org.fpsot.psc.example.event.LicenseRenewedEvent(renewed.id()));
        return LicenseView.of(renewed);
    }
}
