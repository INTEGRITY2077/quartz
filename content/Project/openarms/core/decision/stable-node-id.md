---
type: "summary"
title: "불변 node_id"
tags:
  - "wiki-hygiene"
created: 2026-07-11
updated: 2026-07-16
status: "current"
revision: 1
---
## 한 줄 요약

결정 node에는 declare 시점에 한 번 발급되고 이후 어떤 레인 전이·대체를 거쳐도 값이 바뀌지 않는 node_id를 둔다. 칸반 보드는 이 값을 `card_id`로, decision store는 `DecisionNode.node_id`로 각각 관리하며 두 값은 카드가 만들어질 때 동일하게 맞춰진다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | 없음 |

## 본문

칸반 카드는 레인을 이동할 때마다 slug가 바뀐다(`card` → `card-progress` → `card-verify`). slug를 관계의 기준 주소로 쓰면 접수 시점에 맺은 참조가 진행 시점에는 이미 죽은 주소를 가리키게 된다. 원 결정(`node-id-2.md`, 2026-07-08)은 이를 "정보가 계속 리밸런싱되는 지식그래프에서 참조가 매 전이에 끊기면 온톨로지가 형성조차 안 되는 문제"로 규정하고, DecisionNode에 declare에서 한 번 발급되고 이후 모든 레인 전이를 통과해도 절대 바뀌지 않는 node_id를 두기로 했다.

## 문제

칸반 카드가 레인을 이동할 때마다 식별자(slug)가 바뀐다. 관계가 slug를 참조하면 카드가 다음 레인으로 넘어가는 순간 그 관계는 끊긴다.

## 결정


## 기각한 대안

- slug 자체를 안정화하는 방법 — slug가 레인 정보를 담아야 해서 불가능했다.
- 내용 해시를 id로 쓰는 방법 — 내용이 바뀌면 id도 바뀌어 기각했다.

## 검증

원 결정 문서는 declare 후 advance하면 slug는 `card-x`에서 `card-x-progress`로 바뀌지만 node_id는 동일하게 유지됨을 실동작 20건 테스트로 확인했다고 기록한다. 현재 코드에서는 `store.write_node`가 기존 node_id를 덮어쓰지 않는 조건문과, `supersede`가 `if not successor.node_id: successor.node_id = old.node_id`로 명시적으로 값을 물려주는 두 지점이 이 불변을 직접 집행한다.

## 링크


## 갱신 이력

- 2026-07-11: 오염된 주소와 서사 제목을 지식 단위로 정리하고 이전 문서를 대체했다.
- 2026-07-16: placeholder 좌표·유령 링크 교정, 근거 기반 본문 실질화.
