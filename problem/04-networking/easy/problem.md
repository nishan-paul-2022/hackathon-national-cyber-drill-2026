# 📡 Networking — Easy: "Cleartext Confession"

> 🟢 **Difficulty:** Easy · 🏷️ `capinfos` `tshark` `tcpdump` `pcap` `cleartext`

## Scenario

A packet capture was pulled off a tap on the corporate LAN. Someone logged into
an old **FTP** server — and FTP sends credentials in the clear. Recover the
password that crossed the wire.

## Provided

- `capture.pcap` — the network capture

## Task

1. Get a quick overview of the capture.
2. Follow the FTP control channel and read the login exchange.
3. Extract the password — that's the flag.

**Flag:** the FTP password (`NCD2026{...}`)
