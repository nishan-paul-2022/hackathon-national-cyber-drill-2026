# 📡 Networking — Medium: "DNS Whispers"

> 🟠 **Difficulty:** Medium · 🏷️ `mergecap` `editcap` `tshark` `scapy` `base32` `dns-exfil`

## Scenario

A workstation was quietly leaking data over **DNS**. Each lookup to
`*.exfil.evil-ncd2026.net` carries a chunk of a secret in its subdomain label,
Base32-encoded. The sensor saved the traffic in **two capture files**, and one
query was captured twice (a retransmission).

## Provided

- `part1.pcap`, `part2.pcap` — two halves of the DNS capture

## Task

1. Merge the two captures into one.
2. Remove the duplicate packet.
3. Pull every `*.exfil.evil-ncd2026.net` query name, in order.
4. Join the subdomain labels and Base32-decode them.

**Flag:** the decoded secret (`NCD2026{...}`)
