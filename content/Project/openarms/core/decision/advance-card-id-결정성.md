---
type: summary
title: advance_card 제자리 갱신 id 결정성
tags:
  - "의사결정/식별"
created: 2026-07-10
updated: 2026-07-10
status: "superseded"
revision: 1
---

# advance_card 제자리 갱신 id 결정성

## 한 줄 요약

카드의 결정 node를 제자리에서 갱신하려면 도출 함수에 prior node의 `created`를 그대로 넘겨 id가 결정적으로 같게 나오도록 한다 — 초 경계에서 두 개의 라이브 node가 갈라지던 결함을 정정한다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | 없음 |

## 본문

node id는 `sha256(seat | mission | created)`이고 `created` 기본값은 초 단위 현재 시각이다. 같은 mission이라도 갱신 호출이 1초 경계를 넘으면 `created`가 달라져 id가 달라지고, 결과적으로 두 개의 라이브 node가 같은 카드에 묶여 "한 카드 = 한 결정"이 깨진다. 이전 서술 "mission으로 content-addressed"는 부정확했다 — 실제 주소는 mission과 `created`를 함께 쓴다.

prior `created`를 재사용하면 id가 결정적으로 일치하고, append-only last-wins가 진짜 제자리 갱신으로 작동한다.

## 문제

- 제자리 갱신을 의도한 호출이 초 경계를 넘으면 같은 카드에 라이브 node가 둘 생겼다.
- id 주소가 mission만이 아니라 mission과 시간에 매겨진다는 점이 문서에 잘못 적혀 있었다.

## 결정

- 도출 함수에 prior `created`를 넘겨 id를 결정적으로 고정하고, 갱신을 append-only last-wins 제자리 갱신으로 처리한다.
- 이전 iteration의 "content-addressed by mission" 서술을 정정한다.

## 검증

- 초 경계를 넘기는 테스트로 갱신 후 node 수가 1로 유지됨을 확인했다.
- 같은 mission·prior `created` 입력이 같은 id를 내는 것을 확인해 제자리 갱신을 실증했다.

## 링크


## 갱신 이력

- 2026-07-10: prior created 재사용에 의한 제자리 갱신 결정성 정정을 summary note로 등재.
