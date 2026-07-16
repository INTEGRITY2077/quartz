---
type: "entity"
title: "publish"
tags:
  - "openarms"
created: 2026-07-09
updated: 2026-07-16
revision: 1
status: "current"
---
## 한 줄 요약

publish는 openarms 기록을 사람과 에이전트가 읽는 [[Vocabulary/publish/wiki|wiki]] page, 지도 dataset, viewer scene, 용어 page로 내보내는 core package다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | `wiki.py` · `map.py` · `hexolens.py` · `glossary.py` · `redaction.py` · `[[Vocabulary/publish/code-responsibility-community|community]].py` · `graph_analysis.py` · `hexlattice.py` |

## 본문

publish는 decision store와 note index에서 온 입력을 외부 독자용 산출물로 바꾸는 package다. 문서 page를 만들 때는 public visibility만 통과시키고 배치 위치를 모르면 배치하지 않는다. 지도 dataset과 viewer scene은 코드 tree, node index, triples에서 파생되며 좌표나 sample dataset 입력은 거부한다.

```mermaid
flowchart TD
    A["decision / note 입력"] --> B["publish.wiki — module page"]
    A --> C["publish.map — layered dataset"]
    C --> D["HexoMap viewer scene"]
    A --> E["publish.glossary — term page"]
    B --> F["redaction gate"]
    E --> F
```

### wiki page 생성

`module_pages`는 `list_nodes` 결과를 slug 순서로 읽고 public visibility가 아닌 node를 제외한다. module mapping이 없는 slug도 배치하지 않으므로 위치를 만들지 않는다.


### module page rendering

`render_module_page`는 각 slug를 다시 읽고 public visibility를 확인한 뒤 body를 검사하고 [[Vocabulary/transport/redact|redact]]한 text만 page에 넣는다. 렌더링 뒤에도 내부 누출 검사를 한 번 더 수행한다.


### 지도 dataset

`build_code_tree`는 `src` 아래 Python 파일에서 tree를 만들고 `__pycache__`와 `__init__.py`를 제외한다. `layered_dataset`은 continent, module, node 세 layer와 edges, orphans를 반환하며 좌표 field와 static sample reference를 거부한다.


### viewer scene

`scene_from_tree`와 `scene_for_lens`는 code tree와 index rows, triples rows에서 scene을 만든다. scene 안의 tile 좌표는 내부 계산으로 만들며 입력에 좌표 field가 있으면 거부한다.


### 용어 page

`publish_seed_term_notes`는 seed term 수만큼 term note를 쓴다. `render_term_note`는 정의, 권위출처, 우리용법, 별칭 절을 만들고 `_assert_term_publishable`은 secret·금지 topic·내부 누출을 막는다.


### community 계산

`cluster`는 NetworkX graph를 받아 backend 순서에 따라 community를 계산하고 큰 묶음이나 낮은 cohesion 묶음을 다시 나눈다. `remap_communities_to_previous`는 이전 node→community map과 겹침을 계산해 id 변동을 줄인다.


## 링크


## 갱신 이력

- 2026-07-09: 독자 정의 교정 — 산출물의 독자는 사람과 에이전트(LLM) 공동 (유저 판정).
- 2026-07-11: 사용자 노출 제품·UI 명칭을 HexoMap으로 교정하고 내부 호환 식별자는 코드 경로로만 유지했다.
- 2026-07-16: superseded 대상 참조를 current 후계로 교체, 본문 제목 중복 정리.
