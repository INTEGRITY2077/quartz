---
type: "concept"
title: "worker"
tags:
  - "Vocabulary"
  - "seat"
created: 2026-07-09
updated: 2026-07-16
status: "current"
revision: 1
---

## 한 줄 요약

worker는 [[Vocabulary/seat/pm|PM]]이 나눈 일을 실제로 수행하는 [[Vocabulary/seat/|seat]]이다. 사람과 직접 협상하는 자리가 아니라, 넘겨받은 과제를 실행하고 결과를 돌려주는 실행 권한을 맡는다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 형제 | [[Vocabulary/seat/pm|PM]] · [[Vocabulary/seat/kanban-manager|kanban manager]] · [[Vocabulary/seat/provider|provider]] |
| 하위 | 없음 |

## 뜻

worker는 openarms에서 실행을 맡는 역할이다. 세 가지 권한이 정체를 이룬다.

- 수행: PM이 과제로 정리해 넘긴 일을 맡아 조사·코드·문서 작업을 실제로 진행한다. 실행 중 판단은 하지만 사람과의 최종 조율 창구를 대신하지 않는다.
- 보고: 완료·막힘·검증 결과를 PM에게 되돌려준다. 결과는 검토 가능한 결론과 확인 가능한 근거를 함께 가져야 한다.
- 전문화: 과제 성격에 맞는 skill 묶음을 받아 특정 작업에 맞게 좁아질 수 있다. 같은 worker 역할이라도 설치된 skill과 [[Vocabulary/seat/provider|provider]]에 따라 수행 방식은 달라진다.

worker의 존재 이유는 PM이 모든 일을 직접 붙잡지 않게 하는 데 있다. PM은 지휘와 대변을 맡고 worker는 실행을 맡는다. 기록과 검문은 [[Vocabulary/seat/kanban-manager|kanban manager]]가 맡으므로 worker의 자기 선언만으로 완료 기록이 되지는 않는다.

## 동작 흐름

```mermaid
flowchart TD
    A["넘겨받은 일을 실행한다"] --> B["PM 대화에 작업 결과가 남는다"]
    B --> C["crumble 또는 카드 후보가 된다"]
    C --> D["kanban manager가 카드 작성·근거 검문을 한다"]
    D --> E["core가 결정 저장·카드 진행을 한다"]
    E --> F["declare_card<br/>접수 node 작성"]
    F --> G["advance_card<br/>진행 node 작성"]
    G --> H["advance_card with typed edge<br/>검증 node 작성"]
    H --> I["confirm_card<br/>완료 node 작성"]
    I --> J["condense_cards<br/>정리 node 작성"]
```

worker 흐름은 worker가 직접 board를 고친다는 뜻이 아니다. openarms note는 worker를 넘겨받은 일을 실행하는 역할로 두고 대화에서 생긴 판단은 PM 대화→[[Vocabulary/board/crumble|crumble]] 또는 카드 후보→kanban manager→core로 간다고 서술한다. board note의 실측 흐름은 그 뒤를 접수·진행·검증·완료·정리 node 작성으로 설명한다.

## 권위 참조

- [Background process — Wikipedia](https://en.wikipedia.org/wiki/Background_process) — 앞의 상호작용 흐름과 분리되어 작업을 수행하는 실행 주체의 바탕 개념.
- [Division of labour — Wikipedia](https://en.wikipedia.org/wiki/Division_of_labour) — 한 사람이 모든 일을 하지 않고 역할별로 일을 나누는 조직 원리.

## 우리 계보

- `ROLES`는 `worker`를 `pm`, `kanban_manager`와 함께 허용 role로 둔다. `RoleBinding`은 role과 seat id를 묶고 알 수 없는 role과 빈 seat id를 거부한다.
- `skills_for_seat`는 manifest entry의 `seat_scope`가 요청된 scope를 포함할 때만 해당 skill을 돌려준다. worker는 이 구조로 과제별 도구 묶음을 받을 수 있다.

## 별칭

- 작업 실행자: 독자용 풀이.
- worker: 대화체 표기.

## 링크

- [[Vocabulary/board/kanban]] — worker 결과가 카드 흐름으로 이어지는 board 방식.
- [[Vocabulary/seat/pm|PM]] — 일을 나누고 결과를 모으는 오케스트레이터.
- [[Vocabulary/seat/kanban-manager]] — worker의 결과와 근거가 기록으로 세워지는 경계.
- [[Vocabulary/seat/provider]] — worker seat을 실제로 실행하는 제품 계열.

## 갱신 이력


- 2026-07-11: 권위 참조 평문을 확인된 외부 링크로 보강.
- 2026-07-09: 역할 정체(수행·보고·전문화) 중심의 개정 초안 작성 — binding 설명은 우리 계보로 내림.
- 2026-07-16: superseded 대상 참조를 current 후계로 교체, 본문 제목 중복 정리.
