---
type: "entity"
title: "board"
tags:
  - "openarms"
created: 2026-07-09
updated: 2026-07-16
revision: 1
status: "current"
---

## 한 줄 요약

board는 결정 node를 다섯 lane 카드로 보여 주고 live chat message의 현재 위치를 작은 JSON 기록에 묶어 두는 core package다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | `lifecycle.py` · `projection.py` · `card_state.py` · `lanes.py` |

## 본문

board는 decision store의 node를 lane card로 바꾸는 진행 층이다. `lifecycle.py`는 declare, advance, confirm, condense 단계에서 node를 새 slug로 이어 쓰고 `projection.py`는 같은 node를 같은 text로 렌더링한다. live chat message 위치는 `card_state.py`의 `board_card_state.json`에 저장되며 결정 내용의 source는 decision store에 남는다. 여기서 message 위치는 [[Vocabulary/transport/telegram-thread|thread]] id와 message id의 조합이다.

## 동작 흐름

```mermaid
flowchart TD
    A["declare_card<br/>접수 node 작성"] --> B["advance_card<br/>진행 node 작성"]
    B --> C["advance_card with typed edge<br/>검증 node 작성"]
    C --> D["confirm_card<br/>완료 node 작성"]
    D --> E["condense_cards<br/>정리 node 작성"]
    E --> F["보관 lane<br/>raw member superseded"]
    A -."render_card".-> P["projection text"]
    B -."render_card".-> P
    C -."render_card".-> P
    D -."render_card".-> P
    P --> S["send 또는 edit_message"]
    S --> L["board_card_state.json<br/>card_id ↔ message_id"]
```

### lane 판정

`lane_of_node`는 status와 typed edge, source_ref를 보고 접수·진행·검증·완료·보관 중 하나를 고른다. `projection.py`도 status와 body field, 구조 edge를 같은 방향으로 읽어 화면용 lane을 계산한다.


### live message 갱신

`_post_lane_card`는 같은 card_id가 같은 lane과 같은 thread에 있으면 기존 message를 edit한다. lane이나 thread가 바뀌면 새 message를 보내고 이전 message에는 현재 위치 pointer를 남긴다.


### card body 형식

`format_lane_body`는 lane별 필수 field를 검사하고 `**label**: value` 줄로 body를 만든다. `render_card`는 lane icon, 제목, lane field, source pointer를 합쳐 4~6줄 card text를 만든다.


## 결정 기록


## 링크

- [[Vocabulary/board/kanban-card]] — board가 보여 주는 card 단위.

## 갱신 이력

- 2026-07-09: 능동 관찰 전환 판정 링크 추가 (코드 반영 전).
- 2026-07-16: superseded 대상 참조를 current 후계로 교체, 본문 제목 중복 정리.
