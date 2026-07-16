---
type: "summary"
title: "카드 형식 문제"
tags:
  - "wiki-hygiene"
created: 2026-07-11
updated: 2026-07-16
status: "current"
revision: 1
---
## 한 줄 요약

카드 주소와 관계 표시는 안정된 식별자와 허용된 필드만 사용한다 — advance 나이테 거부, slug 연쇄, 중복 pointer, 내부 문법 노출을 한 수리 묶음으로 잡아 `card_format.validate_golden_card_format`의 정규식 게이트로 봉인했다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | 없음 |

## 본문

2026-07-09 밤 사이 board 카드 형식 결함이 반복 적발됐다(`intake-msg-568`): advance 나이테 거부, slug가 지나치게 연쇄되어 표면과 저장 이름이 읽기 어려워진 문제, pointer 중복, 내부 문법(`kanban_card.declare` 같은 내부 evidence 참조, `msg-NNN` 메시지 참조, `P/W/C` 내부 코드)이 사용자 표면에 그대로 드러나는 문제였다. 결론 노드(`condensed-ea19d9e43572`)는 각각을 개별 사건으로 흩어 처리하지 않고, 카드 전이·나이테·slug·pointer·표면 렌더 규칙을 함께 수리할 요구사항 묶음으로 accepted 상태로 보관했다. 이 노드는 `rolled_up_to:card-ea19d9e43572-progress-verify-accepted`와 `supersedes:card-ea19d9e43572-progress-verify-accepted` edge로 검증 완료 카드를 말아 올렸다.


이 게이트는 발명이 아니라 실제 라이브 사고를 fixture로 고정한 뒤 만들어졌다. `tests/fixtures/board_defects_20260712.jsonl`은 실제 board 메시지 664/663 등 21건의 결함/정상 사례를 message_id 그대로 보존하고(`tests/test_board_defect_fixture.py:9-40`), `test_w85_archive_card_quality.py`는 이 fixture의 메시지 664가 `archive_note_link`로 거부되고 663은 통과함을 검증한다(`:14-26`). 같은 파일은 `card-3ba7e0bd2641`, `condensed-archive-result`, `decision-card-065e6f3f482a`, `node-1234...` 네 종류 slug 패턴이 모두 `internal_slug`로 거부됨을 파라미터화 테스트로 고정했다(`:48-64`).

## 문제

- 카드 전이 과정에서 나이테가 거부되는 사례가 있었다.
- slug가 지나치게 연쇄되어 표면과 저장 이름이 읽기 어려워졌다.
- pointer가 중복되거나 내부 문법이 사용자 표면에 드러나는 문제가 있었다.
- 주소 파편과 중복 pointer가 단계 전이와 검색을 흔들었다.

## 결정

- 결함을 개별 사건이 아니라 board 카드 형식 수리 묶음으로 유지한다.
- 카드 전이, 나이테, slug, pointer, 표면 렌더 규칙을 함께 포함하는 공사 범위로 수리한다.
- 안정된 식별자를 유지하고, 내부 slug·내부 메시지 참조·내부 코드 번호는 정규식 게이트로 공개 카드 본문에서 차단한다.
- 이 결론 자체는 구현 완료가 아니라 수리 요구사항의 accepted 기록이었고, 실제 구현은 `card_format.py`의 게이트 함수들로 이어졌다.

## 검증

- 접수 흔적은 `intake-msg-568`에서 들어왔다.
- 진행~보관 기록은 KM 얼굴로 완료됐고, 결론 노드가 완료 카드를 `rolled_up_to`와 `supersedes`로 보존한다.
- `INTERNAL_SLUG_RE`/`_MESSAGE_REFERENCE_RE`/`_INTERNAL_NUMBER_RE`가 각각 내부 slug, 내부 메시지 참조, 내부 코드 번호를 차단함을 `tests/test_w85_archive_card_quality.py:48-64`와 `tests/test_kanban_lifecycle.py:541-563`가 확인한다.
- `board_defects_20260712.jsonl` fixture의 21개 실측 메시지 ID가 그대로 보존되고 message 664/663이 각각 거부/통과됨을 `tests/test_board_defect_fixture.py`와 `tests/test_w85_archive_card_quality.py:14-26`이 확인한다.
- 경계 입력과 실패 입력을 나눠 결정이 유지되는지 확인한다.

## 링크


## 갱신 이력

- 2026-07-11: 오염된 주소와 서사 제목을 지식 단위로 정리하고 이전 문서를 대체했다.
- 2026-07-16: placeholder 좌표·유령 링크 교정, 근거 기반 본문 실질화.
