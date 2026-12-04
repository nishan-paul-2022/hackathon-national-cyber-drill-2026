#!/bin/bash
read -r query
cat <<'EOF'
Domain Name: ACME-NCD.EXAMPLE
Registry Domain ID: 2026-NCD-0001
Registrar WHOIS Server: whois.acme-registrar.example
Registrar: Acme Registrar LLC
Updated Date: 2026-11-01T09:12:44Z
Creation Date: 2019-03-14T00:00:00Z
Registrar Registration Expiration Date: 2027-03-14T00:00:00Z
Registrant Organization: Acme Field Ops
Registrant State/Province: Ile-de-France
Registrant Country: FR
Registrant Email: ops@acme-ncd.example
Admin Email: admin@acme-ncd.example
Registrar Abuse Contact Email: abuse@acme-registrar.example
Name Server: NS1.ACME-NCD.EXAMPLE
Name Server: NS2.ACME-NCD.EXAMPLE
DNSSEC: unsigned
Remarks: ops maintained by sysadmin — same handle "acme_sysadmin" on every corp platform
>>> Last update of WHOIS database: 2026-12-04T20:00:00Z <<<
EOF
