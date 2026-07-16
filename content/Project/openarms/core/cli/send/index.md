---
type: "entity"
title: "send"
tags:
  - "core"
created: 2026-07-09
updated: 2026-07-16
revision: 1
status: "current"
---
## 한 줄 요약

send는 cli 안에서 바깥 채널로 나가는 경로를 묶은 하위 note다. 현재 코드 기준으로 media send, PM reply, PM edit이 이 묶음에 들어가며 판정 page 둘이 이 경로의 guard와 실패 처리를 설명한다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 형제 | cli의 `wiki`, `board`, `thread`, `media`, `pm` command 표면 |

## 본문


media send는 파일 종류를 photo 또는 document로 나누고 caption을 redaction한 뒤 최근 기록과 비교한다. 같은 파일과 caption 조합이 최근 기록에 있으면 `deduped`를 출력하고 adapter를 호출하지 않는다. bot token이 없거나 파일이 없으면 실패 reason을 출력한다.

[[Vocabulary/seat/pm|PM]] reply는 board surface에 쓰는 일을 먼저 거부한다. 그 뒤 text redaction, 최근 reply ledger dedup, bot token 확인, `[PM]` marker 추가, adapter 호출 순서로 간다. [[Vocabulary/seat/pm|PM]] edit도 board surface 거부와 redaction을 먼저 수행한 뒤 edit binding을 호출한다.

```mermaid
flowchart TD
    A["cli send 계열 입력"] --> B{"경로"}
    B --> M["media send"]
    B --> R["pm reply"]
    B --> E["pm edit"]
    M --> MF["file 존재 + media kind"]
    MF --> MR["caption redact"]
    MR --> MD["recent ledger dedup"]
    MD --> MO["bindings.send_media"]
    R --> RB["reply board surface 거부"]
    RB --> RR["reply text redact"]
    RR --> RD["reply recent ledger dedup"]
    RD --> RO["bindings.bot_api_post"]
    E --> EB["edit board surface 거부"]
    EB --> ER["edit text redact"]
    ER --> EO["bindings.edit_message_text"]
```

### media send

파일 path가 없으면 `missing_file`로 끝난다. caption이 redaction 뒤 빈 문자열이 되면 `empty_after_redact`로 끝난다. 같은 chat, [[Vocabulary/transport/telegram-thread|thread]], media kind, file hash, caption 조합은 최근 ledger에서 찾는다. 실제 전송 후에만 최근 기록을 쓴다는 점이 dedup 기록 시점 판정의 핵심이다.


### PM reply

[[Vocabulary/seat/pm|PM]] reply는 board surface chat으로 보내는 일을 `board_surface_projection_only`로 거부한다. 통과한 text는 redaction 후 dedup key를 만들고 token이 있으면 `sendMessage` payload로 나간다. 최근 ledger window는 90초다.


### PM edit

[[Vocabulary/seat/pm|PM]] edit도 board surface 거부와 redaction을 먼저 한다. edit에는 reply처럼 recent ledger dedup을 쓰지 않고 token 확인 뒤 `edit_message_text` binding으로 보낸다.


## 구조

## 링크

- [[Vocabulary/transport/dedup]] — 최근 기록 기반 중복 검사
- [[Vocabulary/transport/redact]] — 외부 표면으로 나가기 전 text 정리
- [[Vocabulary/board/projection]] — PM reply/edit이 직접 쓰지 않는 board surface

## 갱신 이력

- 2026-07-09: 전수 코드리뷰로 PM edit이 reply dedup/bot_api_post로 합류하지 않게 도식을 분리했다.
- 2026-07-09: cli 송신 경로를 media send, PM reply, PM edit 기준으로 묶은 송신 경로 검문 초안.
- 2026-07-16: superseded 대상 참조를 current 후계로 교체, 본문 제목 중복 정리.
