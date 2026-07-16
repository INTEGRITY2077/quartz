---
type: "entity"
title: "core"
tags:
  - "openarms"
created: 2026-07-09
updated: 2026-07-16
revision: 1
status: "current"
---

## 한 줄 요약

core는 openarms의 엔진 layer다. 결정 저장(decision)·카드 진행(board)·검색과 회상(memory)·발행(publish)·검사(gates)를 비롯한 열 package가 여기 있다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| **위치** | [[Project/openarms/|openarms]] › **core** |
| **형제** | [[Project/openarms/adapters/|adapters]] (바깥세계 연결 층) |
| **커뮤니티** | 용어사전의 [[Vocabulary/board/|board]] · [[Vocabulary/publish/|publish]] · [[Vocabulary/seat/|seat]] · [[Vocabulary/transport/|transport]] 카테고리가 이 층의 모듈과 같은 축이다 |

## 본문


## 구조

```mermaid
flowchart TD
    S["seat / adapters<br/>(바깥세계)"] --> C["cli — 명령 진입점"]
    C --> D["decision — 기록 저장"]
    D --> B["board — 카드 진행"]
    D --> M["memory — 검색·회상"]
    D --> CO["condense — ADR 정리"]
    CO --> P["publish — 표면·지도 산출"]
    G["gates — 나가기 전 검사"] -.wiki·glossary publish 경로에서 검사.-> P
    P --> MX["map / HexoMap — 별도 dataset·scene 계산"]
    B --> T["transport — 바깥 채널 계약"]
```

### decision

결정 기록을 markdown 파일로 읽고 쓴다. `store.write_node`는 쓰기 전에 schema 검사를 부르고 같은 slug 덮어쓰기를 거부한다(append-only). `supersede`는 기존 node를 지우지 않고 successor를 쓴 뒤 대체 상태와 edge를 남긴다.

대표 코드: `decision/store.py` · `decision/schema.py` · `decision/edges.py` · `decision/supersede.py`

### board

decision node 위에서 [[Vocabulary/board/kanban-card|kanban card]]의 진행 상태를 계산하고 [[Vocabulary/board/projection|projection]] text를 만든다. declare·advance·confirm·condense 함수가 store를 읽고 쓴 뒤 live chat에 보낼 text를 만든다. chat message id는 별도 JSON 기록에 둔다 — 저장의 원본은 decision store다.

대표 코드: `board/lifecycle.py` · `board/projection.py` · `board/card_state.py`

### memory

결정 기록을 다시 찾는다. `recall`은 query와 맞는 선례 요약을 만든다. `retrieval`은 BM25·graph PageRank·rank fusion을 섞어 순서를 낸다. `currency`는 기록 시점과 lifecycle edge로 신선도 label을 계산한다.

대표 코드: `memory/recall.py` · `memory/retrieval.py` · `memory/currency.py`

### publish

사람과 에이전트가 읽는 표면과 지도 데이터를 만든다. [[Vocabulary/publish/wiki|wiki]] page 생성, code tree·taxonomy·triples를 합친 지도 dataset, viewer scene, 그리고 공개 전 내부 path·token을 가리는 redaction이 여기 있다.

대표 코드: `publish/wiki.py` · `publish/map.py` · `publish/hexolens.py` · `publish/redaction.py`

### gates

gates는 deterministic 검사 package다. secret 형태 탐지(값은 출력하지 않음), 표면 text의 금지 pattern, core 안의 platform 어휘 혼입, 내용 적정성 — 전부 LLM 없이 규칙으로 검사한다. 다만 모든 publish 산출물에 전역으로 끼어드는 단일 chokepoint는 아니다. wiki/glossary publish 경로에는 누출·표면 검사가 붙고, map/HexoMap 경로는 code tree, taxonomy, dataset, scene 계산을 별도로 수행한다.

대표 코드: `gates/secrets.py` · `gates/text_quality.py` · `gates/independence.py` · `gates/content_adequacy.py`

### runtime

path와 설정을 한 곳에서 해석한다. environment 우선의 directory 계산, JSON config의 알 수 없는 key 거부, `OPENARMS_` environment 값의 빈 값·NUL 거부, 설치 시 home 구조 생성(credential은 쓰지 않음).

대표 코드: `runtime/paths.py` · `runtime/config.py` · `runtime/env.py` · `runtime/install.py`

### seat

[[Vocabulary/seat/|seat]] 계약과 역할 binding을 다룬다. prompt를 넣고 답을 걷는 interface, config에서 [[Vocabulary/seat/pm|PM]]·[[Vocabulary/seat/worker|worker]]·[[Vocabulary/seat/kanban-manager|kanban manager]] 역할 이름 검증, process 기반 seat 구현, skill 꾸러미 manifest 검증이 여기 있다.

대표 코드: `seat/contract.py` · `seat/roles.py` · `seat/process_seat.py` · `seat/skills/manifest.py`

### transport

바깥 채널과 닿는 최소 계약을 둔다. adapter가 구현할 send·edit·thread interface, [[Vocabulary/transport/telegram-thread|thread]] 삭제의 append-only 기록(복원도 event 추가로), inbound 파일의 opaque handle 처리, 같은 credential에 소비자가 둘 붙는 상태의 거부.

대표 코드: `transport/contract.py` · `transport/media.py` · `transport/thread_ledger.py` · `transport/routing.py`

### condense

끝난 결정들을 더 짧은 ADR 형태로 묶는다. typed edge 공유로 cluster를 만들고 decision·problem·alternatives·outcome 절을 담은 정리 node를 만든다.

대표 코드: `condense/cluster.py` · `condense/adr_render.py`

## 읽는 순서

1. engine 전체를 보려면 이 문서를 먼저 읽는다.

## 링크

- [[Vocabulary/board/kanban-card]] — board가 다루는 card 단위
- [[Vocabulary/publish/wiki]] — publish layer의 문서 표면 — 사람과 에이전트가 함께 읽는다
- [[Vocabulary/seat/|seat]] — core를 부르는 실행 주체

## 갱신 이력

- 2026-07-09: 독자 분리 어휘 소탕 — 공동 독자 서술로 통일 (유저 판정 2차).
- 2026-07-09: 독자 정의 교정 — 산출물의 독자는 사람과 에이전트(LLM) 공동 (유저 판정).
- 2026-07-09: monolith 윤문 패스(등급 A) 반영 — 연결어미 쉼표·직역투 교정.
- 2026-07-09: taxonomy 매핑 블록 신설(본문 진입 전 좌표 선언) — 절 이름 음역 교정 포함.
- 2026-07-09: 문단 벽 해체(package별 소절), 본문·표 중복 제거, 모듈 관계 도식(TD) 추가.
- 2026-07-09: 하위 package를 착지 링크로 연결, 정의 문장을 긍정 우선(부정은 소괄호)으로 교정.
- 2026-07-09: 전수 코드리뷰로 gates가 모든 산출 경로에 개입한다는 도식 단정을 줄이고, wiki/glossary와 map/HexoMap 경로 차이를 명시했다.
- 2026-07-09: 코드 실측 기반 전면 재작성 — 전칭 단정("바깥세계를 모른다") 제거.
- 2026-07-11: 사용자 노출 제품·UI 명칭을 HexoMap으로 교정하고 내부 호환 식별자는 코드 경로로만 유지했다.
- 2026-07-16: 충실예시 규격 결손 절 보강 — 하위 목록에서 빠져 있던 cli를 추가하고 package 수를 실측(열)로 정정했다. `src/core` 실측에서 확인된 knowledge_cycle·manager·surface는 아직 전용 wiki 하위 문서가 없어 이번 보강 범위에서 제외했다(후속 판단 필요).
