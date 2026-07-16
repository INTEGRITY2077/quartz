---
type: "concept"
title: "kanban card"
tags:
  - "Vocabulary"
  - "board"
created: 2026-07-09
updated: 2026-07-11
status: "current"
revision: 1
---
## 한 줄 요약

[[Vocabulary/board/kanban-card|kanban card]]는 작업 하나를 결정 node로 붙잡아 두고 board 레인 위에 보이게 하는 openarms의 작업 단위다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 형제 | [[Vocabulary/board/|board]] · [[Vocabulary/board/kanban|kanban]] · [[Vocabulary/board/projection|projection]] · [[Vocabulary/board/crumble|crumble]] |
| 하위 | 없음 |

## 뜻

일반 kanban card는 칸반 보드에서 한 작업 항목을 나타내는 카드다. openarms에서는 `DecisionNode` 하나가 카드의 저장 단위이고 채널에 보이는 카드는 그 node에서 만든 출력이다.

## 권위 참조

- [Kanban board — Wikipedia](https://en.wikipedia.org/wiki/Kanban_board)

## 우리 계보

`declare_card`는 접수 카드가 될 `DecisionNode`를 만들고 저장한 뒤 접수 레인에 게시한다. `advance_card`와 `confirm_card`는 successor node를 만들고 이전 node를 supersede하면서 카드의 레인을 진행시킨다.

## 별칭

- 작업 카드: 독자에게 설명할 때 쓰는 한국어 표현.
- kanban card: 대화체 표기.

## 링크

- [[Vocabulary/board/kanban]] — 카드가 놓이 내용은 방식.
- [[Vocabulary/transport/telegram-thread]] — 카드가 대화 줄기와 연결되는 일반 개념.
- [[Vocabulary/transport/telegram-thread]] — 현재 구현 표면.

## 갱신 이력


- 2026-07-11: 권위 참조 평문을 확인된 외부 링크로 보강.
- 2026-07-09: 용어 체계 정비 초안에서 카드의 저장 단위와 화면 단위를 분리해 서술.
