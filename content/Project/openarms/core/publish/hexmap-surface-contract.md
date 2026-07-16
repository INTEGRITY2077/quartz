---
type: "decision"
title: "HexMap 표면 계약"
tags:
  - "promoted-decision"
  - "publish"
slug: "hexmap-surface-contract"
aliases:
  - "surface contract"
  - "표면 계약"
created: 2026-07-16
updated: 2026-07-16
status: "current"
revision: 1
---

## 한 줄 요약

HexMap 디자인과 그래프 엔진은 별개 제품이 아니라 **published snapshot 하나를 사이에 둔 단일 계약**이며, 그 계약의 필드가 이 노트에 고정된다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| **하위** | 없음 |
| **커뮤니티** | [[Vocabulary/graph/|graph]] 용어군(진화 사건·엣지 종류·출처 상태·판 상태)과 [[Vocabulary/publish/|publish]]가 만나는 판정 page |

## 본문

HexMap 목업과 그래프 엔진 노트가 각각 다른 필드 이름과 소비 방향을 가정하면, 지도 표면과 엔진 산출물이 같은 지식 객체를 다르게 표현하게 된다. 이 노트는 admission 확정 정본에서 published snapshot을 거쳐 HexMap·Quartz로만 흐르는 단방향 소비 구조를, 노드·엣지·진화 사건의 필드 규격과 함께 하나의 계약으로 고정한다.

## 문제

HexMap 디자인과 그래프 엔진이 별개 제품처럼 다뤄지면, 계약 필드가 목업과 코드 사이에서 서로 어긋날 위험이 있었다.

## 결정

- 소비 방향은 단방향이다: admission 확정 정본 → published snapshot → HexMap·Quartz 소비. 지도에서 원장으로의 쓰기는 없다.
- 노드 레코드는 state(current·superseded·pending·unlinked), 유효/기록 시각의 분리(양시제), 근거 좌표, note_path를 가진다.
- 엣지 레코드는 종류([[Vocabulary/graph/supports|supports]]·[[Vocabulary/graph/refutes|refutes]]·[[Vocabulary/graph/contains|contains]]·[[Vocabulary/graph/supersede|supersedes]]), 출처 상태([[Vocabulary/graph/observed|observed]]·[[Vocabulary/graph/inferred|inferred]]·[[Vocabulary/graph/ambiguous|ambiguous]]), [[Vocabulary/graph/edge-weight|가중치]]를 엣지 자체에 가진다.
- 진화 사건은 [[Vocabulary/graph/revise|revise]]·[[Vocabulary/graph/derive|derive]]·[[Vocabulary/graph/supersede|supersede]]·[[Vocabulary/graph/merge|merge]]·[[Vocabulary/graph/split|split]]·[[Vocabulary/graph/retire|retire]]·[[Vocabulary/graph/reclassify|reclassify]] 일곱 가지이며 전부 표면 사건이다.
- [[Vocabulary/graph/pending|pending]] 후보는 card_id만 가지며 node_id를 가장하지 않는다.
- 표면에 등장하는 모든 조어는 [[Vocabulary/graph/|graph]] 등재 노트로 향하는 링크여야 한다 — 용어 표면은 Vocabulary의 투영이다.
- 계약 필드가 비어 있으면 표면은 추정값 대신 `미연결`로 명시 렌더한다.

## 근거

HexMap 0.1.6 목업 다섯 프레임이 이 계약의 시각 문법(선 스타일=출처 상태, 두께=가중치, 파란 알약=사건, 회색 카드=pending)을 고정했고, [[Vocabulary/publish/hexmap|헥스맵]]·[[Vocabulary/publish/wiki-node|위키노드]] 용어 계보가 데이터 의미를 받친다.

## 검증

이 판정의 근거는 HexMap 0.1.6 디자인 목업 다섯 프레임과 WHITEBOOK.md §3.6·§4.3·§4.4·§5 참조이며, 코드나 자동 회귀 테스트 근거는 이 노트에 아직 기록되지 않았다.

## 링크

- [[Vocabulary/graph/|graph]] — 이 계약이 고정하는 엣지·사건·상태 용어군.
- [[Vocabulary/publish/hexmap|헥스맵]] — 표면 소비자 명칭 계보.
- [[Vocabulary/publish/wiki-node|위키노드]] — 계약이 다루는 노드 레코드의 용어 계보.

## 갱신 이력

- 2026-07-16: 최초 등재 — 디자인·엔진 단일 계약 선언, graph 용어 그룹과 동시 신설.
- 2026-07-16: 충실예시 규격 결손 절(taxonomy 좌표 등) 보강.
- 2026-07-16: superseded 대상 참조를 current 후계로 교체, 본문 제목 중복 정리.
