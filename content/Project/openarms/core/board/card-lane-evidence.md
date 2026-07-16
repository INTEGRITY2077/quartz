---
type: "summary"
title: "카드 레인 판정"
tags:
  - "wiki-hygiene"
created: 2026-07-11
updated: 2026-07-16
status: "current"
revision: 1
---
## 한 줄 요약

카드 단계는 관계 종류가 검증 근거일 때만 검증으로 판정한다 — `lane_of_node`는 `supersedes`/`rolled_up_to`를 뺀 typed edge가 하나라도 있어야 "검증" 레인으로 올린다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | 없음 |

## 본문

카드 렌더 레인 오판정 수정(A4) 판정의 문제는 "진행 카드가 검증으로 오판정"되는 사고였다. 원인은 렌더 레인 판정기가 일반 관계까지 검증 근거로 세고 있었기 때문이다 — 관계가 있다는 사실만으로 "검증됐다"고 읽으면, 아직 진행 중인 카드도 관계 하나만 붙는 순간 검증 레인으로 잘못 올라간다.


## 왜 중요한가


## 문제

- 진행 카드가 검증으로 오판정되는 사고가 있었다.
- 일반 관계까지 세면 진행 카드가 검증으로 잘못 보인다.

## 결정

- 검증을 뜻하는 관계(`supersedes`/`rolled_up_to`를 제외한 typed edge)만 단계 계산에 사용한다.
- 렌더 레인 판정(`projection._projection_lane`)은 자체 로직을 갖지 않고 수명주기 정본(`lifecycle.lane_of_node`)에 위임해 판정기가 두 벌로 갈라지지 않게 한다.

## 기각한 대안

- render 계층에 레인 판정을 하드코딩하거나 body 텍스트로 실측을 노출하는 방식은 렌더와 수명주기 판정이 어긋날 위험이 있어 기각했다.

## 검증

- `lane_of_node(progress_node) == "진행"`은 typed edge가 없는 카드가 "진행"으로 남음을 확인한다(`tests/test_kanban_lifecycle.py:198-210`).
- `lane_of_node(verify_node) == "검증"`은 `Edge("current_for", "kanban-lifecycle")`를 붙인 카드가 "검증"으로 올라감을 확인한다(`tests/test_kanban_lifecycle.py:216-229`).
- 레인 판정 일치, 10 passed, 라이브 확인(원 판정 카드 기록).
- 경계 입력과 실패 입력을 나눠 결정이 유지되는지 확인한다.

## 근거 미확보

- `rolled_up_to`만 붙은 카드가 "검증"으로 잘못 올라가지 않음을 직접 확인하는 회귀 테스트(음성 사례)는 `tests/test_kanban_lifecycle.py`에서 찾지 못했다 — `_typed_edges`의 제외 목록 자체를 겨냥한 테스트는 근거 미확보로 남긴다.

## 링크


## 갱신 이력

- 2026-07-11: 오염된 주소와 서사 제목을 지식 단위로 정리하고 이전 문서를 대체했다.
- 2026-07-16: placeholder 좌표·유령 링크 교정, 근거 기반 본문 실질화.
