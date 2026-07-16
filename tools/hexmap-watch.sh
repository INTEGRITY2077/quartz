#!/usr/bin/env bash
# hexmap-watch.sh — HexMap 하트비트: 위키 변경 감지 시 sync + 엔진 재생성.
# DrvFs에서 inotify가 불안정하므로 20초 폴링으로 최신 mtime을 비교한다.
set -u
cd "$(dirname "${BASH_SOURCE[0]}")/.."
WIKI_SRC="/home/mjk79/.openarms/wiki"
STAMP=/tmp/hexmap-watch.last

echo "$(date '+%F %T') hexmap heartbeat start (poll 20s)"
while true; do
  latest=$(find "$WIKI_SRC" -name '*.md' -not -path '*/.git/*' -printf '%T@\n' 2>/dev/null | sort -rn | head -1)
  last=$(cat "$STAMP" 2>/dev/null || echo 0)
  if [ -n "$latest" ] && [ "$latest" != "$last" ]; then
    if bash sync-wiki.sh > /tmp/hexmap-sync.log 2>&1; then
      cp -f quartz/static/hexmap.html public/static/hexmap.html 2>/dev/null || true
      echo "$latest" > "$STAMP"
      # DrvFs에서 quartz 워처가 변경을 못 봐 메모리 구판을 서빙한다 — 서버 재기동이 배포다
      tmux kill-session -t quartz-web 2>/dev/null
      tmux new-session -d -s quartz-web 'cd /mnt/d/0_PROJECT/quartz-web && npx quartz build --serve --port 8080 2>&1 | tee /tmp/quartz-serve.log'
      echo "$(date '+%F %T') rebuilt+served (wiki change) — $(tail -1 /tmp/hexmap-sync.log)"
    else
      echo "$(date '+%F %T') sync FAILED — $(tail -2 /tmp/hexmap-sync.log | head -1)"
    fi
  fi
  sleep 20
done
