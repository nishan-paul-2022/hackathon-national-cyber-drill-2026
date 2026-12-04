# 🔐 Cryptography — Medium: "Fermat's Folly"

> 🟠 **Difficulty:** Medium · 🏷️ `rsactftool` `openssl` `rsa` `fermat`

## Scenario

A developer generated an RSA key in a hurry and picked two primes that are very
close together. That's a fatal mistake — the modulus falls to **Fermat
factorization** in moments. Break the key and decrypt the message.

## Provided

- `key.pub` — the RSA public key (PEM)
- `cipher.txt` — the ciphertext as a decimal integer (`c = m^e mod n`)

## Task

1. Inspect the public key.
2. Factor the modulus (the primes are close → Fermat).
3. Recover the private key and decrypt the ciphertext.

**Flag:** the decrypted message (`NCD2026{...}`)
