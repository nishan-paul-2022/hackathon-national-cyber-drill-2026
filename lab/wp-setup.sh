#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
COMPOSE="docker compose"
WP_URL="http://wordpress"
ADMIN_PASS='S4yfSec-Str0ng-Adm1n-pw'
WEAK_USER="blogadmin"
WEAK_PASS="sunshine"
FLAG="NCD2026{wp_us3r_enum_th3n_pwd_att4ck}"

$COMPOSE up -d wp-db wordpress

echo "[*] waiting for WordPress to respond..."
for i in $(seq 1 60); do
  if $COMPOSE exec -T wordpress curl -s -o /dev/null -w '%{http_code}' http://localhost/ | grep -qE '200|30'; then
    break
  fi
  sleep 3
done

wpcli() { $COMPOSE run --rm -T wpcli wp --url="$WP_URL" "$@"; }

if wpcli core is-installed 2>/dev/null; then
  echo "[*] WordPress already provisioned; leaving as-is."
  echo "[*] target: $WP_URL  (host: http://127.0.0.1:8080)"
  exit 0
fi

echo "[*] installing WordPress core..."
wpcli core install \
  --title="Sayfsec Corp Blog" \
  --admin_user=admin \
  --admin_password="$ADMIN_PASS" \
  --admin_email=admin@sayfsec.local \
  --skip-email

echo "[*] creating weak editor account..."
wpcli user create "$WEAK_USER" "$WEAK_USER"@sayfsec.local \
  --role=editor --user_pass="$WEAK_PASS"

echo "[*] planting posts..."
wpcli post create --post_author="$WEAK_USER" --post_status=publish \
  --post_title="Welcome to the Sayfsec Corp Blog" \
  --post_content="Our new company blog is live. More updates soon."

wpcli post create --post_author="$WEAK_USER" --post_status=private \
  --post_title="DB Migration Notes (internal)" \
  --post_content="Reminder for the migration window. Keep this private. $FLAG"

echo "[*] done."
echo "[*] target: $WP_URL  (host: http://127.0.0.1:8080)"
echo "[*] flag lives in blogadmin's private post."
