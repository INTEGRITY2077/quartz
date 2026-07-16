---
type: "entity"
title: "decision"
tags:
  - "openarms"
created: 2026-07-09
updated: 2026-07-09
revision: 1
status: "current"
---

## 한 줄 요약

decision은 openarms의 결정 node를 markdown 파일로 저장하고 새 node 작성·typed edge·supersede 계보를 검사하는 core package다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | `schema.py` · `store.py` · `edges.py` · `supersede.py` · `lineage.py` |

## 본문

decision은 하나의 판단 단위를 `DecisionNode` dataclass로 다룬다. schema는 slug, status, trust, visibility, source_ref, edges, recorded_at, valid_from, superseded_by를 검사한다. store는 `<slug>.md` 파일을 만들고 같은 slug 덮어쓰기는 거부한다.

## 구조

```mermaid
flowchart TD
    N["DecisionNode"] --> V["schema.validate"]
    V --> W["store.write_node<br/>new file only"]
    W --> R["store.read_node / list_nodes"]
    N --> E["Edge<br/>closed predicate set"]
    W --> S["supersede<br/>successor write"]
    S --> O["old node<br/>status=superseded"]
    E --> L["lineage<br/>parents / children"]
```

### schema

`DecisionNode.validate`는 slug 형식, node_id 형식, 필수 title과 body, status·trust·visibility enum, superseded_by 조건, edge list를 검사한다. 새 write path에서는 edge validation이 strict하게 동작한다.


### store

`write_node`는 node_id와 recorded_at이 없으면 채운 뒤 validate하고 파일을 쓴다. 이미 같은 slug 파일이 있으면 `FileExistsError`를 내며 list는 slug 기준으로 정렬된 markdown 파일을 읽는다.


### typed edge와 계보

`edges.py`는 16개 predicate와 edge kind, confidence 범위를 검사한다. `lineage.py`는 supports, rolled_up_to, supersedes edge만 계보 edge로 사용하고 title이나 body 유사도로 묶지 않는다.


### supersede

`supersede`는 old node를 삭제하지 않고 successor를 새 파일로 쓴다. successor에는 `supersedes` edge가 추가되고 old node는 status=superseded와 superseded_by를 갖는다.


## 링크


## 갱신 이력
