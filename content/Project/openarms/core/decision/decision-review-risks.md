---
type: "summary"
title: "결정 경로 위험"
tags:
  - "wiki-hygiene"
created: 2026-07-11
updated: 2026-07-16
status: "current"
revision: 1
---
## 한 줄 요약

2026-06-25 코드리뷰가 결정 저장·검색·카드 도출 경로에서 High 7·Med 6 결함을 찾았다. 그중 관계 손실(typed edge 덮어쓰기), 직렬화 왕복 오류, 대체(superseded) 노드가 검색 결과에 섞이는 문제가 결정 자료의 신뢰를 직접 낮춘다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | 없음 |

## 본문

리뷰 대상은 마크다운에서 그래프를 뽑는 `md_graph`, 결정 node 직렬화 `node_contract`, 검색 `retrieval`, 그리고 칸반 결정-도출면(`kanban_card`·`kanban_wiki`)이었다(당시 `wiki_chain` 패키지 기준, `openarms-2026-06-25.md`). 세 병렬 리뷰어와 직접 검증을 함께 돌렸다.

## 문제

High 등급 결함 중 결정 자료 신뢰와 직결되는 것:

- **typed edge 덮어쓰기**: `nx.DiGraph.add_edge`가 같은 (u,v) 노드 쌍의 속성을 덮어써 `depends_on`과 `contradicts`가 같은 쌍에 있으면 하나만 남는다 — 그래프는 마크다운 파생물인데 작성자의 typed predicate가 소실된다.
- **직렬화 왕복 깨짐**: `node_contract.render_node`가 본문 앞뒤 개행과 콜론 포함 값을 무인용으로 렌더해 재파싱 시 YAML 오류를 낸다.
- **비어휘 노드 주입**: 그래프 확산 점수(PPR)만으로 쿼리와 한 토큰도 안 겹치는 node가 결과에 들어갈 수 있다.

## 결정

- 나머지 High 6건과 Med 잔여는 접수 카드로 올려 사람의 판단을 기다린다. 자동 승격은 하지 않는다.
- 신규 `wiki_chain`은 기존 `kanban_wiki` 엔진과 독립으로 두고, 두 엔진 통합 여부는 별도 결정으로 미룬다.

## 현재 코드에서 확인되는 대응



## 검증

원 리뷰는 `wiki_chain` 전체에 embedding·faiss·cosine·vector 의존이 없음을 확인해 벡터-free 불변이 유지됨을, community 라벨과 RRF 타이브레이크가 결정적이고 빈 코퍼스 0-나눗셈 가드가 있음을 확인했다고 기록한다. High/Med 목록은 카드로 재현 가능한 형태로 남아 후속 수리가 개별 판단을 거치도록 했다.

## 링크

- relates_to:: [[Vocabulary/board/kanban-card]] — 후속 수리를 사람 판단으로 올리는 기록 단위.

## 갱신 이력

- 2026-07-11: 오염된 주소와 서사 제목을 지식 단위로 정리하고 이전 문서를 대체했다.
- 2026-07-16: placeholder 좌표·유령 링크 교정, 근거 기반 본문 실질화. 현재 코드(recall.py·store.py·edges.py)에서 확인되는 대응을 추가.
