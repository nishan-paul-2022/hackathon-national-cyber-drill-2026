#!/bin/bash
# Run this as root inside the lab to build the privilege-escalation scenario.
set -e
id analyst >/dev/null 2>&1 || useradd -m -s /bin/bash analyst
echo 'NCD2026{suid_p4th_h1j4ck_t0_r00t}' > /root/root.txt
chmod 600 /root/root.txt
mkdir -p /opt/svc
echo "service status: OK" > /opt/svc/status.log
chmod 644 /opt/svc/status.log
cat > /tmp/logcheck.c <<'EOF'
#include <stdlib.h>
#include <unistd.h>
int main(void) {
    setuid(0);
    setgid(0);
    system("cat /opt/svc/status.log");
    return 0;
}
EOF
gcc -O0 -o /usr/local/bin/logcheck /tmp/logcheck.c
chown root:root /usr/local/bin/logcheck
chmod 4755 /usr/local/bin/logcheck
rm -f /tmp/logcheck.c
cp /opt/peass/linpeas.sh /home/analyst/linpeas.sh 2>/dev/null || true
chown analyst:analyst /home/analyst/linpeas.sh 2>/dev/null || true
chmod +x /home/analyst/linpeas.sh 2>/dev/null || true
echo "setup complete. Now become the low-priv user:  su analyst"
