#!/bin/bash
session="${QUARTZ_TMUX_SESSION:-quartz-web}"
echo "=== tmux $session ==="
if tmux has-session -t "$session" 2>/dev/null; then
  echo alive
else
  echo DEAD - restarting
  tmux new-session -d -s "$session" /mnt/d/0_PROJECT/quartz-web/serve-hexomap.sh
fi
c=""
for i in $(seq 1 15); do
  sleep 2
  c=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:8080/ 2>/dev/null)
  if [ "$c" = "200" ]; then break; fi
done
echo "index http=$c"
curl -s -o /dev/null -w "condensed http=%{http_code}\n" http://localhost:8080/condensed-0b19e2680cd5
echo "--- resolve node-id-2 ---"
curl -s http://localhost:8080/condensed-0b19e2680cd5 | grep -oE 'href="\./node-id-2"' | head -1
echo "=== MTProto config keys (redacted) ==="
tr '\0' '\n' < /proc/44806/environ 2>/dev/null | grep -oE 'OPENARMS[A-Z_]*MTPROTO[A-Z_]*|OPENARMS[A-Z_]*API[A-Z_]*|TELEGRAM_API[A-Z_]*|OPENARMS_TELEGRAM_SESSION[A-Z_]*' | sort -u
echo "--- cred files ---"
ls /home/mjk79/.openarms/credentials/ 2>/dev/null
