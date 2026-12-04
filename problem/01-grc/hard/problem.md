# 📋 Risk / Audit / GRC — Hard: "Backup Breach"

> 🔴 **Difficulty:** Hard · 🏷️ `backup` `rsync` `jq` `openssl` `7zip` `integrity`

## Scenario

A backup server was compromised. Forensics recovered a single archive containing the
nightly backup, the restore copy, the backup **policy**, and an encrypted secret.

The attacker tampered with **exactly one file** in the backup tree — and that file
hides the passphrase needed to decrypt the secret.

## Provided

- `backup.7z` — contains `backup/`, `restore/`, `policy.json`, `secret.enc`

## Task

1. Read the backup policy to learn the cipher used.
2. Use an integrity comparison to find the **one tampered file** between `backup/` and `restore/`.
3. Recover the passphrase from it and decrypt `secret.enc`.

**Flag:** the decrypted contents (`NCD2026{...}`)
