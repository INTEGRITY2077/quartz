---
type: "concept"
title: "provider"
tags:
  - "Vocabulary"
  - "seat"
created: 2026-07-09
updated: 2026-07-11
status: "current"
revision: 1
---

## 한 줄 요약

provider는 [[Vocabulary/seat/|seat]]을 실제로 실행하는 외부 CLI 제품 계열이다. 역할의 정체를 정하지 않고 같은 역할을 여러 실행 제품 위에 올릴 수 있게 하는 교체 가능한 실행 바닥이다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 형제 | [[Vocabulary/seat/pm|PM]] · [[Vocabulary/seat/worker|worker]] · [[Vocabulary/seat/kanban-manager|kanban manager]] |
| 하위 | 없음 |

## 뜻

provider는 openarms에서 실행 제품을 맡는 자리다. 세 가지 권한이 정체를 이룬다.

- 실행: Hermes, Claude Code, Antigravity 같은 agent CLI로 seat의 prompt 주입과 답변 수집을 실제 process나 pane 위에서 수행한다.
- 격리: 역할의 책임과 제품별 실행 quirks를 분리한다. [[Vocabulary/seat/pm|PM]], [[Vocabulary/seat/worker|worker]], [[Vocabulary/seat/kanban-manager|kanban manager]]는 역할이고 provider는 그 역할이 올라가는 제품이다.
- 교체: 한 provider를 다른 provider로 바꿔도 role binding과 기록 구조가 유지되게 한다. 특정 CLI 이름을 역할 정의에 박아 넣지 않는 것이 이 용어의 존재 이유다.

provider는 사람에게 보이는 직책이 아니다. PM이 오케스트레이터이고 worker가 실행자이며 kanban manager가 기록·검문·관찰자라면, provider는 그 역할들이 실제로 움직이는 도구 계층이다.

## 동작 흐름

```mermaid
flowchart TD
    A["role binding에서 맡을 역할을 읽는다"] --> B["seat registry에서 provider 값을 읽는다"]
    B --> C{"지원하는 provider 값이다"}
    C -->|아니오| R["실행을 거절한다"]
    C -->|예| D["provider별 seat 객체를 만든다"]
    D --> E["provider CLI의 실행 차이를 adapter가 맡는다"]
    E --> F["seat 계약으로 prompt를 주입하고 답을 걷는다"]
```

provider 흐름은 역할을 고르는 흐름이 아니라, 이미 정해진 역할이 어느 실행 제품 위에서 움직일지 결정하는 흐름이다. 지원하지 않는 provider 값은 조용히 추측하지 않고 실패한다.

## 권위 참조

- [Service provider — Wikipedia](https://en.wikipedia.org/wiki/Service_provider) — 기능을 제공하는 외부 주체라는 일반 개념.
- [Adapter pattern — Wikipedia](https://en.wikipedia.org/wiki/Adapter_pattern) — 서로 다른 구현을 공통 interface 뒤에 숨기는 설계 개념.

## 우리 계보

- `summon_kanban_manager`는 PM과 kanban manager binding을 읽은 뒤 PM seat registry의 provider 값을 상속한다. provider 값이 없거나 지원하지 않는 값이면 fail-closed한다.
- `_seat_for_provider`는 `hermes`, `claude_code`, `antigravity` 계열만 각각의 seat 객체로 만든다. 이 배선은 실행 제품 선택이고 역할 정체 자체는 `ROLES`와 각 role 문서가 맡는다.

## 별칭

- 실행 제품: 독자용 풀이.
- provider: 대화체 표기.

## 링크

- [[Vocabulary/board/kanban]] — provider 위 역할들이 결과를 남기는 board 방식.
- [[Vocabulary/seat/|seat]] — provider 위에서 실제로 움직이는 자리.
- [[Vocabulary/seat/pm|PM]] — provider를 쓸 수 있는 오케스트레이터 역할.
- [[Vocabulary/seat/worker]] — provider 위에서 과제를 실행하는 역할.
- [[Vocabulary/seat/kanban-manager]] — PM provider를 상속해 별도 seat으로 열리는 기록 역할.

## 갱신 이력


- 2026-07-11: 권위 참조 평문을 확인된 외부 링크로 보강.
- 2026-07-09: 역할 정체(실행·격리·교체) 중심의 개정 초안 작성 — 제품 배선 세부는 우리 계보로 내림.
