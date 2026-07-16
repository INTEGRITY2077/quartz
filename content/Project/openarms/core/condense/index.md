---
type: "entity"
title: "condense"
tags:
  - "openarms"
created: 2026-07-09
updated: 2026-07-09
revision: 1
status: "current"
---

## 한 줄 요약

condense는 완료된 decision node 묶음을 edge 기준으로 cluster하고 결론 먼저 읽히는 ADR body를 가진 accepted node를 만드는 core package다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | `cluster.py` · `adr_render.py` |

## 본문

condense는 완료된 decision node를 직접 고치지 않고 새 accepted node를 만들기 위한 준비를 맡는다. `cluster_completed`는 accepted node만 참여시키고 edge 연결 또는 공통 edge target으로 묶는다. `condense_nodes`는 ADR body를 만들고 member마다 `rolled_up_to` edge를 붙인다.

## 동작 흐름

```mermaid
flowchart TD
    A["store.list_nodes"] --> B["accepted node filter"]
    B --> C["edge target graph"]
    C --> D["cluster_completed<br/>sorted slug groups"]
    D --> E["condense_nodes"]
    E --> F["render_adr<br/>decision first"]
    F --> G["accepted DecisionNode<br/>rolled_up_to edges"]
```

### cluster

`cluster_completed`는 status가 accepted인 node만 고른다. 두 node 사이에 직접 edge가 있거나 두 node가 같은 target을 가리키면 같은 component가 된다.


### ADR body

`render_adr`는 title, decision, problem, alternatives, outcome이 모두 있어야 한다. output은 H1 title, decision paragraph, 문제·대안·결과 section 순서로 만들어진다.


### journey prose gate

`render_adr`는 하려 했, 했었다, 해보았 pattern을 포함하면 ValueError를 낸다. 이 규칙은 과정 서술을 정리 body에 넣지 않기 위한 deterministic gate다.


### condensed node

`condense_nodes`는 cluster member를 slug로 정렬하고 각 member를 validate한 뒤 accepted·private node를 만든다. source_ref에는 member slug 목록을 넣고 edges에는 `rolled_up_to` edge를 member마다 넣는다.


## 링크

- [[Vocabulary/publish/wiki-note]] — 정리 결과가 더 긴 지식 글 후보가 되는 방향.

## 갱신 이력
