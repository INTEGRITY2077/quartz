---
type: "concept"
title: "kanban"
tags:
  - "Vocabulary"
  - "board"
created: 2026-07-09
updated: 2026-07-11
status: "current"
revision: 1
---
## 한 줄 요약

[[Vocabulary/board/kanban|kanban]]은 일을 카드로 나누고 단계별 흐름으로 관리하는 방식이며 openarms에서는 결정 기록과 채널 표면을 잇는 board 기준이다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 형제 | [[Vocabulary/board/|board]] · [[Vocabulary/board/kanban-card|kanban-card]] · [[Vocabulary/board/projection|projection]] · [[Vocabulary/board/crumble|crumble]] |
| 하위 | 없음 |

## 뜻

일반 용어로 kanban은 작업 항목을 카드로 보고 단계별 열에서 이동시키는 관리 방식이다. openarms에서는 이 방식이 접수·진행·검증·완료·보관 다섯 단계로 표현된다.

## 권위 참조

- [Kanban — Wikipedia](https://en.wikipedia.org/wiki/Kanban)

## 우리 계보

`LANE_ENV_VARS`는 접수·진행·검증·완료·보관 다섯 레인을 환경 변수로 둔다. `lane_of_node`는 결정 node의 상태와 근거 유무로 어느 레인에 놓일지 계산한다.

## 별칭

- 간반: 한국어 표기.
- kanban board: 카드와 레인을 함께 가리킬 때 쓰는 표현.

## 링크

- [[Vocabulary/board/kanban-card]] — 한 작업의 카드 단위.
- [[Vocabulary/board/projection]] — board가 보이는 방식.
- [[Vocabulary/board/crumble]] — 카드가 생기는 입력.

## 갱신 이력


- 2026-07-11: 권위 참조 평문을 확인된 외부 링크로 보강.
- 2026-07-09: 용어 체계 정비 초안에서 뜻·권위 참조·우리 계보·별칭·링크 슬롯을 맞춤.
