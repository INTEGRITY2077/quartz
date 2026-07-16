---
type: "entity"
title: "cli"
tags:
  - "core"
created: 2026-07-09
updated: 2026-07-16
revision: 1
status: "current"
---
## 한 줄 요약

cli는 [[Vocabulary/seat/|seat]]이 openarms 기능을 명령줄에서 부르는 진입점이다. 현재 확인한 parser는 board, wiki, media, pm, [[Vocabulary/transport/telegram-thread|thread]] 같은 command를 한 파일에서 나누고 송신 경로에는 [[Vocabulary/transport/redact|redact]]와 [[Vocabulary/transport/dedup|dedup]] guard를 둔다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|

## 본문


parser에 잡힌 command는 `doctor`, `board`, `recall`, `publish`, `map`, `wiki`, `media`, `install`, `pm`, `manager`, `observe`, `thread`다. `wiki`는 local [[Vocabulary/publish/wiki-note|wiki note]]를 search, read, write, enrich, publish 같은 하위 command로 다룬다. `media send`와 `pm reply/edit`은 바깥으로 나가는 경로라 파일 존재, redaction, dedup, bot token, board surface 거부 같은 검사를 거친다.

```mermaid
flowchart TD
    A["openarms 명령"] --> B["argparse parser"]
    B --> C{"command 분기"}
    C --> W["wiki: note search/read/write/enrich"]
    C --> M["media send: file + caption 검사"]
    C --> P["pm reply/edit: board surface + text 검사"]
    C --> T["thread: ledger + live option 검사"]
    M --> G["redact · dedup · bot token"]
    P --> G
    G --> O["bindings / adapter 호출"]
    T --> L["thread deletion ledger"]
```

### wiki command

`wiki` command는 local wiki root를 기준으로 note를 검색하고 읽고 쓴다. `write`는 note type을 받아 canon gate를 거치며 `enrich`는 decision store를 읽어 [[Vocabulary/publish/wiki-note|wiki note]] 초안을 만든다. `publish`는 한 note를 publish directory로 복사한 뒤 quartz build를 호출한다.


### media send

`media send`는 파일이 실제 파일인지 먼저 본다. caption은 PM reply와 같은 redaction 함수를 거치고 빈 text가 되면 보내지 않는다. 같은 chat, thread, media kind, file hash, caption 조합은 최근 기록과 비교해 다시 보내지 않는다. 기록은 `bindings.send_media`가 돌아온 뒤에 남는다.


### pm reply/edit

`pm reply`와 `pm edit`은 board surface로 지정된 chat에는 쓰지 않는다. reply는 text를 redaction한 뒤 최근 reply ledger로 dedup을 검사한다. edit은 redaction 뒤 `edit_message_text` binding을 호출한다.


### thread command

`thread` command는 읽기와 변경을 나눈다. live 변경은 `--apply-live` option 뒤에 있고 delete는 ledger 기록 실패 시 adapter 호출로 넘어가지 않는 경로를 갖는다.


## 판정


## 링크

- [[Project/openarms/core/|core]] — cli가 속한 engine layer
- [[Vocabulary/transport/dedup]] — 최근 송신 중복 검사
- [[Vocabulary/transport/redact]] — 외부 표면으로 나가기 전 text 정리
- [[Vocabulary/seat/|seat]] — cli를 부르는 실행 주체

## 갱신 이력

- 2026-07-09: taxonomy 블록, send 하위 링크, command별 구조를 코드 실측 기준으로 정리한 송신 경로 검문 초안.
- 2026-07-16: 본문 제목 중복 정리(판정 절 분리), mermaid 라벨 태그 오류 수정, superseded 대상 링크를 current 후계(dedup-recording·guarded-send-path)로 교체.
