#!/bin/bash
printf 'corp-beacon v2\r\n'
printf 'reply with the token BEACON-ACK to receive the payload\r\n'
read -r line
line="${line%$'\r'}"
if [ "$line" = "BEACON-ACK" ]; then
  printf 'NCD2026{r0gu3_s3rv1c3_h4ndsh4k3}\r\n'
else
  printf 'denied\r\n'
fi
