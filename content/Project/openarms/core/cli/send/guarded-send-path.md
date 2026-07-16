---
type: "summary"
title: "송신 단일 경로"
tags:
  - "wiki-hygiene"
created: 2026-07-11
updated: 2026-07-16
status: "current"
revision: 1
---
## 한 줄 요약

외부 송신은 가림과 표면 검사를 거치는 한 경로로 모은다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | 없음 |

## 본문



## 문제

우회 경로는 검사를 빠뜨릴 수 있다. 세 진입점(media send, pm reply, pm edit)이 각자 다른 곳에서 board surface·redaction 검사를 반복 구현했다면 한 곳만 갱신되고 다른 경로가 빠지는 사고가 가능하다. 공통 envelope 함수 하나로 모으면 이 위험이 구조적으로 닫힌다.

## 결정

모든 송신이 같은 검사 경로를 지나게 한다. board surface 거부와 redaction은 `_prepare_outbound_envelope`/`_edit_pm_message`에서 공통으로 수행하고, dedup 대조는 재시도 가능한 두 경로(media send, pm reply)에서 수행한다.

## 검증

`tests/test_thread_cli.py:842-858`(`test_pm_edit_refuses_board_surface_and_redacts_text_before_edit`)는 board surface chat으로의 edit이 거부되고, 통과한 text에서 경로·비밀 패턴이 redaction됨을 확인한다. `tests/test_thread_cli.py:959-972`(`test_pm_reply_refuses_kanban_board_surface_before_sending`)는 board surface chat으로의 reply가 transport 호출 전에 거부됨을 확인한다.

## 링크

- [[Vocabulary/transport/redact|redact]] — 이 경로가 적용하는 가림 용어.
- [[Vocabulary/board/projection|projection]] — pm reply/edit이 직접 쓰지 않는 board surface.

## 갱신 이력

- 2026-07-16: placeholder 좌표·유령 링크 교정, 근거 기반 본문 실질화.
- 2026-07-11: 오염된 주소와 서사 제목을 지식 단위로 정리하고 이전 문서를 대체했다.
