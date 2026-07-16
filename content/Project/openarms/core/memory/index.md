---
type: "entity"
title: "memory"
tags:
  - "openarms"
created: 2026-07-09
updated: 2026-07-09
revision: 1
status: "current"
---

## 한 줄 요약

memory는 decision store에서 선례를 pull 방식으로 찾아, 순위·신선도 label·advisory 표기를 붙인 짧은 digest를 돌려주는 core package다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | `recall.py` · `retrieval.py` · `currency.py` · `vault.py` |

## 본문

memory는 새 판단을 만들기 전에 decision store의 과거 node를 다시 읽는 층이다. `recall`은 query token을 만들고 `retrieval.rank`의 순서를 받아 authority node를 고른다. 결과 digest에는 trust, freshness label, supersede origin 표시가 들어간다.

## 동작 흐름

```mermaid
flowchart TD
    Q["query"] --> T["recall tokenization"]
    T --> N["store.list_nodes"]
    N --> R["retrieval.rank"]
    R --> A["authority resolution<br/>supersede chain"]
    A --> F["accepted_only / score filter"]
    F --> C["currency_label"]
    C --> D["plain-text digest"]
    F --> Z["COLD START<br/>if no hit"]
```

### recall

`recall`은 query가 비면 `COLD START`를 돌려준다. hit가 있으면 authority node별로 중복을 줄이고 token_cap이 있으면 아래쪽 hit부터 줄인다.


### ranking

`retrieval.rank`는 title과 body token으로 BM25 점수를 만들고 source_ref 반복에는 specificity 보정을 곱한다. 그래프 Personalized PageRank 점수와 lexical 점수는 RRF로 합쳐진다.


### freshness와 terminal 처리

`currency_label`은 recorded_at과 now의 차이를 fresh, aging, stale로 나눈다. terminal_ids는 superseded node와 accepted lifecycle edge의 target을 terminal set에 넣는다.


### vault boundary

`vault.py`는 per-seat memory directory를 repo 밖으로 잡는다. repo_root 안쪽으로 resolve되면 ValueError를 낸다.


## 링크

- [[Vocabulary/publish/wiki-note]] — 더 긴 지식 글을 읽기 전의 선례 축.

## 갱신 이력
