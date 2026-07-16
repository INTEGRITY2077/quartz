---
type: "concept"
title: "dedup"
tags:
  - "Vocabulary"
  - "transport"
created: 2026-07-09
updated: 2026-07-11
status: "current"
revision: 1
---
## 한 줄 요약

[[Vocabulary/transport/dedup|dedup]]은 같은 입력이나 같은 소유권이 두 번 처리되지 않도록 대조해 거르는 처리다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 형제 | [[Vocabulary/transport/|transport]] · [[Vocabulary/transport/telegram-thread|telegram-thread]] · [[Vocabulary/transport/redact|redact]] |
| 하위 | 없음 |

## 뜻

dedup은 deduplication의 줄임말이며 중복 데이터를 제거하거나 중복 처리를 막는 일반 기법이다. openarms에서는 listener 입력과 route 소유권에서 중복을 줄이 내용은 데 쓰인다.

## 권위 참조

- [Data deduplication — Wikipedia](https://en.wikipedia.org/wiki/Data_deduplication)

## 우리 계보

listener의 `merge_burst`는 같은 chat/thread key의 빠른 메시지를 한 inbound item으로 합친다. `assert_single_consumer`는 같은 `ThreadRef`를 두 route가 claim하면 예외를 내어 중복 consumer를 막는다.

## 별칭

- 중복 제거: 독자용 풀이.
- 디덥: 대화체 표기.

## 링크

- [[Vocabulary/transport/telegram-thread]] — 중복 route 검사의 주소 단위.
- [[Vocabulary/transport/telegram-thread]] — listener burst가 들어오는 구현 표면.

## 갱신 이력


- 2026-07-11: 권위 참조 평문을 확인된 외부 링크로 보강.
- 2026-07-09: 용어 체계 정비 초안에서 데이터 중복과 route 중복 방지를 함께 설명.
