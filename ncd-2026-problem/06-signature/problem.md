# 06 · Digital Signatures

> **National Cyber Drill 2026** — Digital Signatures category (BGD e-GOV CIRT)

---

## Challenge index

| # | Challenge | Artifact | Flag format |
|:-:|:--|:--|:--|
| 1 | [Broken Chain of Trust](#1--broken-chain-of-trust) | `broken-chain-of-trust.zip` | `NCD2026{flag}` |
| 2 | [The Altered Contract II: Countersigned](#2--the-altered-contract-ii-countersigned) | `altered-contract-countersigned.zip` | `NCD2026{flag}` |

---

## 1 · Broken Chain of Trust

The Ministry of Land received a sealed e-Nothi order (`sealed_order.enc`). It may
only be opened using the certificate of the ONE officer whose digital-signature
certificate is genuinely trustworthy today. Seven officers' certificates were
found in a shared folder, and all of them look official. Some were revoked, some
have expired, and one was issued by a fake "Padma Sub CA" that copies the real
CA's name exactly. The only thing you can fully trust is the national root
certificate (`root_ca.pem`).

> 1. Find the ONE officer certificate that chains correctly to the root, is
>    within its validity period, and is not revoked.
> 2. The order's password is the first 16 characters of that certificate's
>    SHA-256 fingerprint (lowercase, no colons).
> 3. Decrypt the order with that password.

```bash
openssl enc -d -aes-256-cbc -pbkdf2 -iter 100000 -in sealed_order.enc -pass pass:<password>
```

| | |
|:--|:--|
| **Artifact** | `ncd-2026-problem/06-signature/broken-chain-of-trust.zip` |
| **Flag format** | `NCD2026{flag}` |

---

## 2 · The Altered Contract II: Countersigned

After last month's incident, CPTU now has every Notification of Award (NOA)
countersigned by the winning contractor. Yet a new complaint has arrived about
tender `CPTU/2026/WORKS/00742` (flood shelter, Netrokona): the published PDF names
a contractor and contract value that CPTU says its officer never approved. The
file carries TWO digital signatures, and both verify as VALID:

1. the Deputy Director (Tender), CPTU — signed **FIRST**, when the award was issued;
2. the contractor's Managing Director — signed **LATER**, when accepting it.

> Recover the authorization reference exactly as it stood when the CPTU officer
> signed.

| | |
|:--|:--|
| **Artifact** | `ncd-2026-problem/06-signature/altered-contract-countersigned.zip` |
| **Flag format** | `NCD2026{flag}` |
