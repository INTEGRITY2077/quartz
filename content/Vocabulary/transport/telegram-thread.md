---
type: "concept"
title: "Telegram thread"
tags:
  - "Vocabulary"
  - "transport"
created: 2026-07-09
updated: 2026-07-11
status: "current"
revision: 1
---
## 한 줄 요약

[[Vocabulary/transport/telegram-thread|Telegram thread]]는 Telegram forum topic 기능을 openarms의 대화·board 표면으로 쓰는 구현 단위다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 형제 | [[Vocabulary/transport/|transport]] · [[Vocabulary/transport/redact|redact]] · [[Vocabulary/transport/dedup|dedup]] |
| 하위 | 없음 |

## 뜻

Telegram에서는 forum topic이 그룹 안의 주제별 대화 줄기 역할을 한다. openarms 문서에서는 일반 [[Vocabulary/transport/telegram-thread|thread]]와 구분해, Telegram 제품의 topic 기능을 쓰는 경우 이 이름을 쓴다.

## 권위 참조

- [Telegram API — Forum topics](https://core.telegram.org/api/forum)

## 우리 계보

`TelegramTransport`는 Telegram forum chat 위에서 `Transport`를 구현한다고 선언한다. lane skeleton은 접수·진행·검증·완료·보관 topic이며 listener는 bot token 하나에 getUpdates consumer 하나만 허용하는 lock을 둔다.

## 별칭

- topic: Telegram 공식 문서의 기능 이름.
- 텔레그램 스레드: 한국어 설명용 표현.

## 링크

- [[Vocabulary/transport/telegram-thread]] — 제품 중립 개념.
- [[Vocabulary/board/kanban-card]] — 현재 thread 위에 놓이 내용은 카드.
- [[Vocabulary/transport/dedup]] — listener 처리에서 필요한 중복 방지 계열.

## 갱신 이력


- 2026-07-11: 권위 참조 평문을 확인된 외부 링크로 보강.
- 2026-07-09: 용어 체계 정비 초안에서 Telegram 고유 기능과 중립 thread를 분리.
