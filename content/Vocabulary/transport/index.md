---
type: "concept"
title: "transport"
tags:
  - "Vocabulary"
  - "transport"
created: 2026-07-09
updated: 2026-07-16
revision: 1
status: "current"
---
## 한 줄 요약

transport 카테고리는 제품 중립 channel 계약, Telegram 구현, 중복 방지, 공개 전 가림 처리를 묶는다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| **위치** | [[Vocabulary/|용어사전]] › transport |
| **형제** | [[Vocabulary/board/|board]] · [[Vocabulary/publish/|publish]] · [[Vocabulary/seat/|seat]] · [[Vocabulary/graph/|graph]] |
| **하위** | [[Vocabulary/transport/telegram-thread|telegram-thread]] · [[Vocabulary/transport/redact|redact]] · [[Vocabulary/transport/dedup|dedup]] |
| **커뮤니티** | [[Vocabulary/transport/|transport]] 카테고리 index — 이 권역 용어들의 읽는 순서를 잡는다 |

## 하위 목록

| 용어 | 읽는 이유 |
|---|---|
| [[Vocabulary/transport/telegram-thread]] | 현재 Telegram forum topic 구현. |
| [[Vocabulary/transport/dedup]] | 중복 입력과 중복 route 방지. |
| [[Vocabulary/transport/redact]] | 외부 표면으로 나가기 전 가림 처리. |

## 읽는 순서

2. [[Vocabulary/transport/telegram-thread]]에서 Telegram 구현을 확인한다.
3. [[Vocabulary/transport/dedup]]과 [[Vocabulary/transport/redact]]로 안전장치를 읽는다.

## 링크


## 갱신 이력

- 2026-07-09: 전수 코드리뷰로 제품 중립 contract와 Telegram 구현을 같은 링크로 반복하던 표기를 분리했다.
- 2026-07-09: 용어 체계 정비 초안으로 제품 중립 개념과 Telegram 구현을 분리.
- 2026-07-16: 충실예시 규격 결손 절 보강 — 형제에 graph 추가(발행 루트 실측 5개 카테고리 정합). 하위 목록(telegram-thread·redact·dedup)은 `Vocabulary/transport` 실측과 이미 일치함을 확인.
