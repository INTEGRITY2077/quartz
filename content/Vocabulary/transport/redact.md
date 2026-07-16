---
type: "concept"
title: "redact"
tags:
  - "Vocabulary"
  - "transport"
created: 2026-07-09
updated: 2026-07-16
status: "current"
revision: 1
---
## 한 줄 요약

[[Vocabulary/transport/redact|redact]]는 밖으로 나가기 전 내부 경로·token·id 같은 민감한 조각을 가리거나 차단하는 처리다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| **위치** | [[Vocabulary/transport/|transport]] › redact |
| **형제** | [[Vocabulary/transport/|transport]] · [[Vocabulary/transport/telegram-thread|telegram-thread]] · [[Vocabulary/transport/dedup|dedup]] |
| **하위** | 없음 |
| **커뮤니티** | [[Vocabulary/transport/|transport]] 바깥 채널 축 — [[Vocabulary/seat/|seat]] 실행 주체와 만난다 |

## 뜻

일반 용어로 redact는 공개 문서나 출력에서 민감한 부분을 제거하거나 가리는 일이다. openarms에서는 publish와 transport 경계에서 같은 계열의 검사를 적용한다.

## 권위 참조

- [Redaction — Wikipedia](https://en.wikipedia.org/wiki/Redaction)

## 우리 계보

`reject_internal_leakage`는 wiki publish gate와 같은 내부 누출 정규식을 재사용한다. `redact`는 경로, token 모양, 긴 secret, 긴 숫자 id를 각각 비공개 표지로 바꾼다.

## 별칭

- 가림 처리: 독자용 풀이.
- 리댁트: 대화체 표기.

## 링크

- [[Vocabulary/publish/wiki]] — 발행 전 검사 대상.
- [[Vocabulary/transport/telegram-thread]] — 외부 표면으로 나가는 경계.

## 갱신 이력

- 2026-07-09: 용어 체계 정비 초안에서 publish gate와 송신 경계의 공통 검사를 연결.
- 2026-07-16: 충실예시 규격 점검 — 좌표 표(형제: transport·telegram-thread·dedup)와 링크가 실제 폴더 구조와 일치함을 확인, 변경 없음.
