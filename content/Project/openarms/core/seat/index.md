---
type: "entity"
title: "seat"
tags:
  - "openarms"
created: 2026-07-09
updated: 2026-07-16
revision: 1
status: "current"
---
## 한 줄 요약

[[Vocabulary/seat/|seat]]는 core가 외부 agent CLI를 prompt 제출, 상태 관찰, reply 수집이라는 좁은 interface로 다루게 하는 package다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | `contract.py` · `process_seat.py` · `roles.py` · `skills/manifest.py` |

## 본문

seat package는 agent 실행 주체를 role과 process contract로 나눈다. contract는 IDLE, BUSY, DEAD 상태와 submit, collect method만 공개한다. role binding은 config에서 오며 [[Vocabulary/seat/pm|PM]]과 [[Vocabulary/seat/kanban-manager|kanban manager]]는 각각 정확히 하나여야 한다. [[Vocabulary/board/kanban|kanban]] 관련 역할 이름도 여기서 검사된다.

```mermaid
flowchart TD
    A["role config"] --> B["roles.py binding validation"]
    B --> C["Seat contract"]
    C --> D["ProcessSeat"]
    E["skill manifest"] --> F["skills_for_seat"]
    F --> C
```

### contract

`SeatState`는 IDLE, BUSY, DEAD 상태를 정의한다. `Seat` abstract class는 `state`, `submit`, `collect` 세 method를 요구하고 `submit`은 IDLE이 아닐 때 `SeatBusyError`를 내야 한다고 적는다.


### process seat

`ProcessSeat`는 one-shot CLI process용 구현이다. handle이 없으면 IDLE, process가 끝나지 않았으면 BUSY, exit code가 0이면 IDLE, 그 외에는 DEAD로 본다. submit은 BUSY일 때 거부하고 collect는 완료 전에는 None을 반환한다.


### role binding

`ROLES`는 `pm`, `worker`, `kanban_manager` 세 값을 둔다. `load_bindings`는 config shape를 엄격히 검사하고 PM과 kanban manager가 각각 하나인지 확인한다.


### skill manifest

skill manifest는 top-level `skills`만 허용하고 각 entry는 `name`, `seat_scope`, `install_as`만 허용한다. duplicate skill name과 duplicate install name을 거부하고 실제 `SKILL.md`가 없는 name도 거부한다.


## 링크


## 갱신 이력

- 2026-07-16: superseded 대상 참조를 current 후계로 교체, 본문 제목 중복 정리.
