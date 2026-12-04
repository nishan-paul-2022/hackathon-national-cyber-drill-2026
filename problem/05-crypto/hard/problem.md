# 🔐 Cryptography — Hard: "Common Ground"

> 🔴 **Difficulty:** Hard · 🏷️ `rsa` `common-modulus` `pycryptodome` `sympy`

## Scenario

The same message was sent to one RSA recipient twice — but encrypted under **two
different public exponents** that share the **same modulus `n`**. When the two
exponents are coprime, the message can be recovered without ever factoring `n`.

## Provided

- `params.txt` — contains `n`, `e1`, `e2`, `c1`, `c2`
  (`c1 = m^e1 mod n`, `c2 = m^e2 mod n`, same `m`)

## Task

1. Find Bézout coefficients `a, b` with `a·e1 + b·e2 = 1`.
2. Reconstruct `m = c1^a · c2^b mod n` (invert a ciphertext for any negative exponent).
3. Convert `m` back to bytes.

**Flag:** the recovered message (`NCD2026{...}`)
