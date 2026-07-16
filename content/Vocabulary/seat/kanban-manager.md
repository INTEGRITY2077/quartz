---
type: "concept"
title: "kanban manager"
tags:
  - "Vocabulary"
  - "seat"
created: 2026-07-09
updated: 2026-07-16
status: "current"
revision: 1
---
## 한 줄 요약

kanban manager는 일하는 쪽 대신 기억을 지는 [[Vocabulary/seat/|seat]]이다. [[Vocabulary/seat/pm|PM]] 대화에서 나온 결정을 [[Vocabulary/board/kanban-card|kanban card]]로 세우고 근거 없는 기록은 거절한다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 형제 | [[Vocabulary/seat/pm|PM]] · [[Vocabulary/seat/worker|worker]] · [[Vocabulary/seat/provider|provider]] |
| 하위 | 없음 |

## 뜻

kanban manager는 board 기록을 맡는 openarms 역할이다. 세 가지 권한이 정체를 이룬다.

- 기록 — 대화에서 나온 결정과 작업 사건을 카드로 세우고 카드 한 장을 사건이 쌓이 내용은 단일 기록으로 유지한다.
- 검문 — 카드에 실리는 문장의 근거를 따진다. 근거 없는 자기 선언은 거절한다 — 일하는 쪽의 완료 선언이 그대로 기록이 되는 것을 막는 자리다.

PM의 보조자가 아니라 별도 seat이다 — 대화를 맡는 자리와 기억을 맡는 자리를 나눈 것이 이 역할의 존재 이유다.

## 동작 흐름


### 현재 구현 — 수신

```mermaid
flowchart TD
    A["crumble 신호를 받는다"] --> B["근거를 검문한다"]
    B -->|근거 없음| R["기록을 거절한다"]
    B -->|근거 있음| C{"같은 일의 카드가 이미 있다"}
    C -->|예| D["그 카드에 사건을 덧붙인다<br/>(같은 message를 고쳐 쓴다)"]
    C -->|아니오| E["카드를 새로 세운다 (접수 lane)"]
    D --> F["진행 · 검증 · 완료로 lane을 옮긴다"]
    E --> F
    F --> G["오래 쌓인 카드는 정리해 wiki로 넘긴다"]
```


### 판정된 방향 — 관찰 (코드 반영 전)

```mermaid
flowchart TD
    A["PM 대화 기록을 지켜본다"] --> B["결정의 순간을 찾아낸다"]
    S["crumble 신호가 오면<br/>그 지점을 먼저 본다"] --> B
    B --> C["근거를 검문한다"]
    C -->|근거 없음| R["기록하지 않고 근거를 되묻는다"]
    C -->|근거 있음| D["카드를 세우거나 덧붙인다"]
    D --> A
```

수신형과 달리 시작점이 자기 자신이다 — 아무도 던져 주지 않아도 대화 기록을 읽고 crumble은 놓치지 말라는 신호로 우선순위만 끌어올린다. 기록의 완전성이 PM 한 자리의 성실함에서 풀려나는 것이 이 전환의 목적이다.

## 권위 참조

- [Kanban board — Wikipedia](https://en.wikipedia.org/wiki/Kanban_board) — 카드가 열을 건너며 작업 상태를 드러내는 board 관행.
- [Scribe — Wikipedia](https://en.wikipedia.org/wiki/Scribe) — 일하는 사람 대신 기록을 전담하는 자리의 원형.

## 우리 계보

- `load_bindings`는 kanban_manager binding이 정확히 하나 있는지 검사한다. `summon_kanban_manager`는 PM과 kanban manager binding을 읽고 PM [[Vocabulary/seat/provider|provider]]를 상속해 전용 pane과 [[Vocabulary/transport/telegram-thread|thread]]를 만든다.

## 별칭

- board 기록 담당 — 독자용 풀이.
- kanban manager — 대화체 표기.

## 링크

- [[Vocabulary/board/crumble]] — 신호로 받는 사건 입력.
- [[Vocabulary/board/kanban-card]] — 이 역할이 세우는 카드.
- [[Vocabulary/seat/pm|PM]] — 대화를 맡는 이웃 역할이자 관찰 대상.

## 갱신 이력


- 2026-07-11 — 권위 참조 평문을 확인된 외부 링크로 보강.
- 2026-07-09 — 동작 흐름을 2절로 나눠 현재 구현(수신)과 판정된 방향(관찰) 도식을 병기했다(유저 지적 — 판정된 흐름 누락).
- 2026-07-09 — taxonomy 좌표 블록 추가 (유저 지적 — 좌표 없는 페이지 금지).
- 2026-07-09 — 동작 흐름 도식 추가 — 역할 항목은 용어 풀이로 끝나지 않는다 (유저 판정).
- 2026-07-09 — 용어 체계 정비 초안에서 단일 binding과 PM provider 상속 근거를 명시.
- 2026-07-09 — 역할 정체(기록·검문·관찰) 중심으로 재서술 — 소환 배선만 있던 항목을 판정 반영해 개정 (유저 지적).
- 2026-07-16: superseded 대상 참조를 current 후계로 교체, 본문 제목 중복 정리.
