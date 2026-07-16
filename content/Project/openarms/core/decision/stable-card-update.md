---
type: "summary"
title: "카드 갱신 식별"
tags:
  - "wiki-hygiene"
created: 2026-07-11
updated: 2026-07-16
status: "current"
revision: 1
---
## 한 줄 요약

"한 카드 = 한 결정" 불변을 지키기 위해 카드 갱신은 결정적 식별자로 제자리에서 일어나야 한다. 이 원칙은 2026-07-10에 "prior `created` 재사용"으로 처음 결정됐고, 지금 코드에서는 board 레저의 불변 `card_id`를 결정 node의 `node_id`로 그대로 쓰는 방식으로 같은 불변을 지킨다 — 구현 지점은 원 결정 이후 옮겨갔다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | 없음 |

## 본문

2026-06-25 코드리뷰(`openarms-2026-06-25.md`)는 `advance_card_decision`의 시간의존 id를 Med 등급 결함으로 지목했다: 당시 node id는 `sha256(seat | mission | created)`였고 `created` 기본값이 초 단위 현재 시각이라, 같은 mission이라도 갱신 호출이 1초 경계를 넘으면 `created`가 달라져 id가 달라졌다. 결과적으로 두 개의 라이브 node가 같은 카드에 묶여 "한 카드 = 한 결정"이 깨졌다. 원 결정(`advance-card-id-결정성.md`, `advance-card-decision-id-prior-created.md`)은 도출 함수에 prior node의 `created`를 그대로 넘겨 id를 결정적으로 고정하는 방식으로 이 결함을 즉시 고쳤다.

## 문제

- 제자리 갱신을 의도한 호출이 초 경계를 넘으면 같은 카드에 라이브 node가 둘 생겼다.
- id 주소가 mission만이 아니라 mission과 시간에 매겨진다는 점이 문서에 부정확하게 서술돼 있었다("content-addressed by mission").

## 결정 — 원 결정과 현재 구현의 차이

- **2026-07-10 원 결정**: 도출 함수에 prior `created`를 넘겨 `sha256(seat|mission|created)` 산식의 입력을 고정한다.

## 검증

원 결정 문서는 초 경계를 넘기는 테스트로 갱신 후 node 수가 1로 유지됨을 확인했고, 같은 mission·prior `created` 입력이 같은 id를 내는 것으로 제자리 갱신을 실증했다고 기록한다. 현재 코드에서 상응하는 보장은 `advance_card`가 기존 `card_id`(레저 키)를 찾아(`find_card`) 그 키 아래에서 successor를 쓰는 트랜잭션(`card_state_transaction`)으로 나타난다 — id가 매 호출 재계산되지 않으므로 시간 경계 분기 자체가 발생하지 않는다.

## 링크


## 갱신 이력

- 2026-07-11: 오염된 주소와 서사 제목을 지식 단위로 정리하고 이전 문서를 대체했다.
- 2026-07-16: placeholder 좌표·유령 링크 교정, 근거 기반 본문 실질화. 원 결정(시간 해시 고정)과 현재 코드(레저 card_id 상속)의 구현 차이를 명시.
