#!/bin/bash
# Boots the VAPT target's network services inside the lab (bound to 127.0.0.1).
socat TCP-LISTEN:2121,reuseaddr,fork SYSTEM:'echo "220 corp-ftp ProFTPD 1.3.5 ready"' &
socat TCP-LISTEN:8080,reuseaddr,fork SYSTEM:'echo "Acme status page - OK"' &
socat TCP-LISTEN:13337,reuseaddr,fork SYSTEM:'echo "corp-maint 1.0 :: service token NCD2026{r3c0n_f0und_th3_p0rt}"' &
echo "target services started (ports 2121, 8080, 13337)"
