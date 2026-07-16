#!/usr/bin/env bash
# sync-wiki.sh — project the OpenArms wiki notes into Quartz's content/ dir
# and (re)generate the landing page. Local-only HexMap projection substrate.
set -euo pipefail

WIKI_SRC="/home/mjk79/.openarms/wiki"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CONTENT="$HERE/content"

mkdir -p "$CONTENT"

# Superseded notes ARE published (계보 보존 — supersedes:: 링크가 404가 되지 않게).
# 표면에서의 구분은 Quartz NodeIdBadge가 superseded 배너 + 후계 링크로 담당한다 (2026-07-16).

# 1) Mirror the whole wiki tree (subdirs included) so upstream moves/deletions
#    propagate. index.md is regenerated below; .git and wiki-internal logs stay out.
rsync -a --delete \
  --exclude '.git' \
  --exclude '/index.md' \
  --exclude '/log.md' \
  "$WIKI_SRC"/ "$CONTENT"/
echo "synced $(find "$WIKI_SRC" -name '*.md' -not -path '*/.git/*' | wc -l) note(s) -> $CONTENT"

# 2) Generate the landing page. Note list is derived from the synced tree —
#    never hand-listed (파생값 손기입 금지).
{
  cat <<'EOF'
---
title: "OpenArms 지식지도"
---

이 사이트는 OpenArms 프로젝트의 설계 결정을 자동으로 엮은 **지식지도**입니다. 각 노트는 칸반 보드의 한 결정 카드에서 승격된 **wiki note**로, 프로젝트 배경을 모르는 독자도 하나의 결정이 무엇을·왜 정했는지 읽어낼 수 있도록 정의·용어·출처·갱신이력을 갖춥니다. 노트끼리의 링크는 결정 사이의 의존 관계를 드러내며, 그래프·역링크·전문 검색으로 지도 전체를 탐색할 수 있습니다.

## wiki note

EOF
  python3 - "$CONTENT" <<'PY'
from pathlib import Path
import re
import sys

content = Path(sys.argv[1])
for note in sorted(content.glob("*.md")):
    if note.name == "index.md":
        continue
    text = note.read_text(encoding="utf-8")
    frontmatter = re.match(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", text, re.DOTALL)
    title_match = re.search(r"^title:\s*(.*?)\s*$", frontmatter.group(1), re.MULTILINE) if frontmatter else None
    title = title_match.group(1).strip().strip("\"'") if title_match else ""
    if not title:
        print(f"warning: omitted {note.name}: missing frontmatter title", file=sys.stderr)
        continue
    title = re.sub(r"\[\[(?:[^]|]+\|)?([^]]+)\]\]", r"\1", title)
    title = title.replace("[", r"\[").replace("]", r"\]")
    path = note.relative_to(content).with_suffix("").as_posix()
    # Keep Quartz prettyLinks from treating a slash inside a human title as a path.
    print(f"- [{title}<!-- title -->]({path})")
PY
  printf '\n## 갈래\n\n- [[Vocabulary/index|Vocabulary]]\n- [[Project/openarms/index|Project]]\n- [HexMap 지도](/static/hexmap.html?v=%s)\n' "$(date +%s)"
} > "$CONTENT/index.md"
echo "wrote $CONTENT/index.md"

# 3) HexMap 정적 지도를 content에서 파생 (파생값 손기입 금지)
python3 "$HERE/tools/build-hexmap.py"
