# Solutions — 08 · Email Security

> **National Cyber Drill 2026** — Email Security category (BGD e-GOV CIRT)
>
> **Toolkit:** `curl` · `base64` · `python3`

**Target:** `http://114.130.119.18:10006/` (live cyber-range; 5 gated questions that
unlock one at a time). The evidence is a single email served at `/artifact`, with
two attachments. **All 5 answers below were verified correct by the server.**

## Index

| # | Question | Flag |
|:-:|:--|:--|
| 1 | [Internal relay first verified](#question-1--internal-relay-where-the-attacker-first-verified) | `NDC2026{api-worker-09.internal}` |
| 2 | [Earliest XFF IP + TZ offset](#question-2--earliest-upstream-ip-in-xff--sender-workstation-tz-offset) | `NDC2026{192.0.2.88, -0300}` |
| 3 | [Lookalike Reply-To domain](#question-3--lookalike-domain-in-reply-to) | `NDC2026{vendor-bi1ling.example.net}` |
| 4 | [Urgency lure link](#question-4--urgency-lure-link-nested-base64) | `CTF{m1m3_b0und4ry_4nd_4uth_byp4ss_2026}` |
| 5 | [Suspicious attachment](#question-5--suspicious-attachment-html-smuggling) | `CTF{html_smuggling_payload_detected}` |

---

### Step 0 — Pull the evidence

**Command**
```bash
W=lab/workspace/08-email; mkdir -p "$W"
B=http://114.130.119.18:10006
curl -s -c "$W/cj.txt" "$B/" -o /dev/null                    # get session cookie
curl -s -b "$W/cj.txt" "$B/artifact" -o "$W/artifact.html"   # the email (headers + MIME)
```

The email `invoice_discrepancy.eml` is a BEC/invoice lure that passes SPF/DKIM/DMARC
(vendor-side ATO). The key is the `Received:` chain (read bottom-up = oldest first):

```
#4 from mx-edge02...           by mailbox04.corp-target.example.com   14:22:08 +0000
#3 from o4.mail.vendor-billing (198.51.100.44) by mx-edge02.corp-target 14:22:05 +0000
#2 from (helo=api-worker-09.internal) by o4.mail.vendor-billing.example.net 14:21:59 +0000
#1 from unknown (HELO DESKTOP-9K2L8P) (203.0.113.199)
       by api-worker-09.internal with ESMTPA id 102938475
       (Authenticated sender: svc_billing_api@vendor-billing.example.net);
       Mon, 30 Nov 2026 11:21:54 -0300
```

Relevant headers:
```
Reply-To: "Vendor Billing Support" <billing@vendor-bi1ling.example.net>   (note the "1")
X-Forwarded-For: 192.0.2.88, 203.0.113.199
```

---

## Question 1 · internal relay where the attacker first verified

The oldest hop (#1) is the attacker's workstation `DESKTOP-9K2L8P` (203.0.113.199)
connecting **authenticated** (`ESMTPA`, `Authenticated sender: svc_billing_api@…`)
into the vendor's first internal relay — `api-worker-09.internal`.

### Flag
```
NDC2026{api-worker-09.internal}
```

## Question 2 · earliest upstream IP in XFF + sender-workstation TZ offset

`X-Forwarded-For: 192.0.2.88, 203.0.113.199` → leftmost = original client =
`192.0.2.88`. The sender-workstation `Received` line (hop #1, `DESKTOP-9K2L8P`)
is stamped `-0300`.

### Flag
```
NDC2026{192.0.2.88, -0300}
```

## Question 3 · lookalike domain in Reply-To

`Reply-To: …<billing@vendor-bi1ling.example.net>` — `vendor-bi1ling` uses a digit
`1` in place of the `l` (homoglyph of `vendor-billing`).

### Flag
```
NDC2026{vendor-bi1ling.example.net}
```

## Question 4 · urgency lure link (nested base64)

The `text/html` body part (base64) contains a tracker link:
`http://redirect.tracker-link.example.org/c?u=<base64>`. Decoding the `u=` param:

**Command**
```bash
echo 'aHR0cDovL2FudGktdmVuZG9yLWJpbGxpbmcuZXhhbXBsZS5vcmcvYXV0aC9yZW1pdD9zZXNzaW9uPUNURnttMW0zX2IwdW5kNHJ5XzRuZF80dXRoX2J5cDRzc18yMDI2fQ==' | base64 -d
# -> http://anti-vendor-billing.example.org/auth/remit?session=CTF{m1m3_b0und4ry_4nd_4uth_byp4ss_2026}
```

### Flag
```
CTF{m1m3_b0und4ry_4nd_4uth_byp4ss_2026}
```

## Question 5 · suspicious attachment (HTML smuggling)

The `INV-99281_Remittance.html` attachment (base64) contains a `payloadB64` const:

**Command**
```bash
echo 'Q1RGe2h0bWxfc211Z2dsaW5nX3BheWxvYWRfZGV0ZWN0ZWR9' | base64 -d
# -> CTF{html_smuggling_payload_detected}
```

### Flag
```
CTF{html_smuggling_payload_detected}
```

---

### Notes

- The PDF attachment (`INV-99281_Invoice_Notice.pdf`, base64) is a benign decoy:
  "URGENT REMITTANCE INSTRUCTIONS", defanged `hxxp://` reference, and the same
  `vendor-bi1ling` reply-to — no flag inside.
- Submission endpoint: `POST /answer` with form fields `stage` (1–5) and `answer`;
  questions unlock sequentially and the server returns "Correct"/"Incorrect".
