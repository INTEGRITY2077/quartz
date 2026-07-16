---
type: "concept"
title: "PM"
tags:
  - "Vocabulary"
  - "seat"
created: 2026-07-09
updated: 2026-07-16
status: "current"
revision: 1
---
## 한 줄 요약

PM(project manager)은 사람과 대화하는 유일한 창구이자 역할들을 지휘하는 오케스트레이터 [[Vocabulary/seat/|seat]]이다. 요청을 과제로 다듬고 실행은 [[Vocabulary/seat/worker|worker]]에게, 기록은 [[Vocabulary/seat/kanban-manager|kanban manager]]에게 맡긴다.

이 문서에서 [[Vocabulary/board/kanban|kanban]]은 board 흐름을 가리키며 kanban manager는 그 흐름의 기록 역할 이름이다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 형제 | [[Vocabulary/seat/kanban-manager|kanban manager]] · [[Vocabulary/seat/worker|worker]] · [[Vocabulary/seat/provider|provider]] |
| 하위 | 없음 |

## 뜻

PM은 openarms에서 사람을 상대하는 자리다. 아래 세 권한은 운영 판정의 역할 기준이며 현재 src 실측은 `ROLES`의 `pm` 값과 binding cardinality, 그리고 [[Vocabulary/seat/kanban-manager|kanban manager]]가 PM provider를 상속하는 소환 경로까지다.

- 대화 — 사람의 요청을 받는 유일한 창구다. 흐릿한 요청을 되물어 과제로 다듬고 과제로 여문 대화에는 제목을 붙이고 결정의 순간마다 [[Vocabulary/board/crumble|crumble]]을 흘린다.
- 지휘 — 자기 손으로 일하지 않는다. 일을 나눠 worker에게 맡기고 결과를 검수해 사람에게 돌려준다 — 오케스트레이터라는 이름이 여기서 온다.
- 대변 — 사람 확인이 필요한 결정만 골라 가져가고 나머지는 스스로 진행한다. 사람의 시간을 지키는 것이 이 자리의 기준이다.

역할의 경계는 닫혀 있지 않다 — 조율을 시작점으로, 사람을 안내하는 자리로 확장될 수 있게 정의를 열어 둔다. (제품 이름이 아니라 role binding의 한 값이며 설정 안에 정확히 하나 있어야 한다.)

## 동작 흐름


```mermaid
flowchart TD
    A["사람의 요청을 받는다"] --> B["되물어 과제로 다듬고 제목을 붙인다"]
    B --> C["일을 나눠 worker에게 맡긴다"]
    C --> D["결정의 순간마다 crumble을 흘린다"]
    C --> E["결과를 검수한다"]
    E --> F{"사람 확인이 필요한 결정이다"}
    F -->|예| G["사람에게 가져가 확인을 받는다"]
    F -->|아니오| H["스스로 진행한다"]
    G --> I["사람에게 회보한다"]
    H --> I
```


## 권위 참조

- [Project manager — Wikipedia](https://en.wikipedia.org/wiki/Project_manager): 일을 직접 하지 않고 계획·조율·인도로 책임지는 직무.
- [Orchestration (computing) — Wikipedia](https://en.wikipedia.org/wiki/Orchestration_(computing)): 여러 실행 주체를 하나의 흐름으로 지휘하는 개념.

## 우리 계보

- `ROLES`에는 `pm`, `worker`, `kanban_manager`가 들어 있다. `load_bindings`는 PM binding이 정확히 하나인지 검사하고 [[Vocabulary/seat/kanban-manager|kanban manager]] 소환 코드는 PM seat registry에서 [[Vocabulary/seat/provider|provider]]를 물려받는다.

## 별칭

- project manager — 전체 이름.
- 조율자 — 독자용 풀이.

## 링크

- [[Vocabulary/seat/|seat]] — PM이 앉는 자리.
- [[Vocabulary/seat/worker]] — PM이 일을 넘기는 역할.
- [[Vocabulary/seat/kanban-manager]] — PM의 기록 부담을 나누는 역할이자 PM 대화의 관찰자.

## 갱신 이력


- 2026-07-11 — 권위 참조 평문을 확인된 외부 링크로 보강.
- 2026-07-09 — taxonomy 좌표 블록 추가 (유저 지적 — 좌표 없는 페이지 금지).
- 2026-07-09 — 동작 흐름 도식 추가 (역할 항목 형 개정).
- 2026-07-09 — 용어 체계 정비 초안에서 role cardinality 근거를 명시.
- 2026-07-09 — 유저 검문 판정으로 한 줄 요약의 오케스트레이터 정의와 kanban manager 원어를 복원했다. PM 동작 흐름은 운영 판정으로 한정하고 src 실측 범위는 role binding과 kanban manager 소환 경로로 제한했다.
- 2026-07-09 — 역할 정체(대화·지휘·대변) 중심으로 재서술 — binding 값 설명뿐이던 항목을 오케스트레이터 정의로 개정, 축소 정의 금지 기판정 반영 (유저 지적).
- 2026-07-16: superseded 대상 참조를 current 후계로 교체, 본문 제목 중복 정리.
