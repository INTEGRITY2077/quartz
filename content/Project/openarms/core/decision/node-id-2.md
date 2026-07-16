---
title: 불변 node_id 도입 — 리밸런싱 생존 참조 앵커
type: summary
tags:
  - "promoted-decision"
  - "권역/decision"
created: 2026-07-08
updated: 2026-07-08
status: "superseded"
revision: 1
---

## 한 줄 요약

불변 node_id 도입 — 리밸런싱 생존 참조 앵커: DecisionNode에 declare에서 한 번 발급되고 이후 모든 레인 전이를 통과해도 절대 바뀌지 않는 불변 node_id를 두었다. 모든 온톨로지 참조는 가변 slug이나 위치가 아니라 이 node_id에 바인딩한다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | 없음 |

## 본문

불변 node_id 도입 — 리밸런싱 생존 참조 앵커은 칸반 카드가 레인을 이동할 때마다 식별자(slug)가 바뀐다(card→card-progress→card-verify). 그래서 접수 시점에 맺은 참조가 진행 시점엔 이미 죽는다. 정보가 계속 리밸런싱되는 지식그래프에서 참조가 매 전이에 끊기면 온톨로지가 형성조차 안 되는 문제를 다루는 개념이다.

## 왜 중요한가


## 문제

칸반 카드가 레인을 이동할 때마다 식별자(slug)가 바뀐다(card→card-progress→card-verify). 그래서 접수 시점에 맺은 참조가 진행 시점엔 이미 죽는다. 정보가 계속 리밸런싱되는 지식그래프에서 참조가 매 전이에 끊기면 온톨로지가 형성조차 안 된다.

## 결정

# 불변 node_id 도입 — 리밸런싱 생존 참조 앵커
DecisionNode에 declare에서 한 번 발급되고 이후 모든 레인 전이를 통과해도 절대 바뀌지 않는 불변 node_id를 두었다. 모든 온톨로지 참조는 가변 slug이나 위치가 아니라 이 node_id에 바인딩한다.

## 기각한 대안

slug 자체를 안정화하는 방법은 slug이 레인 정보를 담아야 해서 불가능했다. 내용 해시를 id로 쓰는 방법은 내용이 바뀌면 id도 바뀌어 기각했다.

## 검증

declare 후 advance하면 slug은 card-x에서 card-x-progress로 바뀌지만 node_id는 동일하게 유지됨을 실동작으로 확인했다. 20건 테스트 통과.

## 링크

- 결정 간 연결 없음 — 이 결정은 아직 다른 결정과의 지식 관계를 선언하지 않았다.

## 갱신 이력

- 2026-07-08: 결정 노드 `node-id-2`에서 배경지식0 wiki note와 위키노드 메타데이터를 생성했다.

## 부록 (유도 데이터)

아래는 기계가 자동으로 붙인 출처·연결 기록입니다. 사람은 읽지 않고 넘어가도 됩니다.

- 노드 아이디(node_id): `node-5928419612cf4d3aad08665832c2a02c`
- 상태(status): `accepted`
- 기계 연결(typed_link): `condenses` → `node-id-progress-verify-accepted` (종류=hierarchical, 확신도=1.0)
- 기계 연결(typed_link): `supersedes` → `node-id-progress-verify-accepted` (종류=hierarchical, 확신도=1.0)
