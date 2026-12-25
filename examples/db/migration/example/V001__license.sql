-- SPDX-License-Identifier: Community-Spec-1.0
-- First migration of the synthetic capability "example", under db/migration/example (CAP-400),
-- in the schema example that the capability owns (CAP-401). No foreign key reaches another
-- schema (CAP-402). Synthetic data only.
CREATE TABLE example.license (
    license_id   uuid        NOT NULL,
    holder_ref   varchar(64) NOT NULL,
    issued_on    date        NOT NULL,
    years_held   integer     NOT NULL DEFAULT 0,
    state        varchar(32) NOT NULL,
    CONSTRAINT license_pk PRIMARY KEY (license_id)
);

CREATE TABLE example.renewal (
    renewal_id   uuid        NOT NULL,
    license_id   uuid        NOT NULL,
    requested_at timestamptz NOT NULL,
    outcome      varchar(32) NOT NULL,
    CONSTRAINT renewal_pk PRIMARY KEY (renewal_id),
    CONSTRAINT renewal_license_fk FOREIGN KEY (license_id) REFERENCES example.license (license_id)
);
