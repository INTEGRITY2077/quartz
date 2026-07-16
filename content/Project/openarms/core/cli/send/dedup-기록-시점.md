---
type: summary
title: dedup 기록 시점 판정
tags:
  - "의사결정/결함 판정"
created: 2026-07-09
updated: 2026-07-09
status: "superseded"
revision: 1
---

## 한 줄 요약

송신 [[Vocabulary/transport/dedup|dedup]] 기록은 실제 전송 성공 뒤에만 남긴다고 판정했다. 이 page에서 확인한 회귀 테스트는 `test_media_send_failed_attempt_does_not_dedup_retry_before_real_send`다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | 없음 |

## 본문

문제는 실패한 전송 시도까지 최근 기록에 남기는 흐름이었다. 그러면 같은 media send를 곧바로 재시도할 때 실제 adapter 호출 전에 dedup에 걸릴 수 있다. 현재 코드에서 media send는 file hash와 caption으로 dedup key를 만들고 `bindings.send_media`가 돌아온 뒤 `_pm_reply_recent_record`를 호출한다.


## 동작 흐름

```mermaid
flowchart TD
    A["media send"] --> B["file 확인"]
    B --> C["caption redact"]
    C --> D["dedup key 계산"]
    D --> E{"최근 90초 기록에 있음"}
    E -->|yes| F["deduped 출력"]
    E -->|no| G{"bot token 있음"}
    G -->|no| H["missing_bot_token"]
    G -->|yes| I["bindings.send_media"]
    I --> J["recent ledger 기록"]
```

## 문제

실패한 시도까지 기록하면 다음 재시도가 실제 전송 전에 막힌다. 이 page는 media send 경로만 판정한다. [[Vocabulary/seat/pm|PM]] reply의 dedup은 `_pm_reply_duplicate`에서 검사와 기록이 붙어 있어 같은 구조라고 단정하지 않았다.

## 결정

media send는 adapter 호출이 성공한 뒤에만 최근 기록을 쓴다. token 누락처럼 adapter 호출 전 실패한 경로에서는 기록을 쓰지 않는다.

## 검증

- 검증자: 송신 경로 검문 초안 작성 [[Vocabulary/seat/|seat]].
- 회귀 테스트: `tests/test_thread_cli.py::test_media_send_failed_attempt_does_not_dedup_retry_before_real_send`.
- 테스트 내용: token이 없을 때 첫 실행은 `missing_bot_token`으로 실패하고 adapter 호출이 0회다. token을 넣은 뒤 같은 argv로 재시도하면 `sendPhoto`가 1회 호출된다.

### 검증 경로



## 기각한 대안

- dedup 제거: 같은 파일 재전송 방지는 `test_media_send_detects_document_and_dedupes_same_file_without_second_send`가 확인하는 기능이라 제거하지 않는다.
- 실패도 기록: 실패 후 재시도를 막는 결함을 남기므로 기각한다.

## 결과


## 링크

- [[Vocabulary/transport/dedup]] — 최근 기록 기반 중복 검사

## 갱신 이력

- 2026-07-09: 송신 경로 검문 초안에서 90초 window, 회귀 테스트 이름, 검증 범위를 명시.
