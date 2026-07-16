---
type: "summary"
title: "dedup 기록 시점"
tags:
  - "wiki-hygiene"
created: 2026-07-11
updated: 2026-07-16
status: "current"
revision: 1
---
## 한 줄 요약

[[Vocabulary/transport/dedup|dedup]] 기록은 실제 송신 성공 뒤에만 남긴다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | 없음 |

## 본문



## 문제


## 결정

성공을 확인한 뒤 기록한다. `_send_media`와 `_send_pm_reply` 두 경로 모두 이 순서를 지킨다.

## 검증

`tests/test_reply_unify.py:789-821`(`test_send_pm_reply_records_only_on_transport_success_so_retry_is_not_silenced`)는 첫 전송이 transport에서 실패한 뒤 재시도가 실제로 두 번째 시도로 transport에 도달함을 확인한다. `tests/test_thread_cli.py:815-839`(`test_media_send_failed_attempt_does_not_dedup_retry_before_real_send`)는 토큰 누락으로 실패한 첫 시도 뒤 재시도가 dedup되지 않고 정상 전송됨을 확인한다. `tests/test_thread_cli.py:788-812`(`test_media_send_detects_document_and_dedupes_same_file_without_second_send`)는 성공한 뒤에만 같은 파일 재전송이 `deduped`로 억제됨을 확인한다.

## 링크

- [[Vocabulary/transport/dedup|dedup]] — 이 판정이 구현하는 용어.

## 갱신 이력

- 2026-07-16: placeholder 좌표·유령 링크 교정, 근거 기반 본문 실질화.
- 2026-07-11: 오염된 주소와 서사 제목을 지식 단위로 정리하고 이전 문서를 대체했다.
