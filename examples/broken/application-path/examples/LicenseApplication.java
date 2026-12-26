// SPDX-License-Identifier: Community-Spec-1.0
// Broken copy: a capability declares the REST root itself (CAP-403).
package org.fpsot.psc.example.runtime;

import jakarta.ws.rs.ApplicationPath;
import jakarta.ws.rs.core.Application;

@ApplicationPath("/example-api")
public class LicenseApplication extends Application {
}
