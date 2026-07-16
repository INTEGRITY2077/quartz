---
type: "entity"
title: "openarms"
tags:
  - "프로젝트"
created: 2026-07-09
updated: 2026-07-16
revision: 1
status: "current"
---

## 한 줄 요약

openarms는 컨텍스트 윈도우의 부패를 관리하기 위해 기억의 외주화를 도와주는 솔루션이다 — 기억 관리의 자동화.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 형제 | 없음 — 이 문서가 프로젝트 루트다 |
| 하위 | [[Project/openarms/core/|core]] · [[Project/openarms/adapters/|adapters]] |

## 본문

openarms는 [[Vocabulary/seat/pm|PM]]이 대화에서 흘린 판단을 [[Vocabulary/seat/kanban-manager|kanban manager]]가 [[Vocabulary/board/crumble|crumble]]과 카드 흐름으로 받아 적고 가치가 확인된 기록을 사람과 에이전트가 읽는 지식으로 돌려주게 하는 프로젝트다. 핵심 처리는 [[Project/openarms/core/|core]]가 맡고 바깥 채널과 실행 주체의 차이 내용은 [[Project/openarms/adapters/|adapters]]가 맡는다.



이 흐름은 성공 경로만 다루지 않는다. 명령과 산출물은 검사에서 막힐 수 있고 위험한 실행이나 질문 대기 상태는 사람 확인을 먼저 요구한다. 외부 채널의 실패도 조용히 성공으로 바꾸지 않고 재시도하거나 보류 기록에 남긴다.

## 동작 흐름

```mermaid
flowchart TD
    A["PM 대화"] --> B["crumble 또는 카드 후보"]
    B --> K["kanban manager: 카드 작성·근거 검문"]
    K --> C["core: 결정 저장·카드 진행"]
    C --> D["검사: 비밀·문장 품질·내용 적정성"]
    D -->|통과| E["wiki note와 지도 산출 후보"]
    E --> M["memory: 검색·회상"]
    M -->|"다음 대화에 기억 요약으로"| A
    D -->|거절| R["거절 사유 반환"]
    A --> Q["위험하거나 애매하면 사람 확인을 기다린다"]
    Q --> C
    C --> T["바깥 채널로 보낸다 (adapters 경유)"]
```

### core와 adapters

core는 기록, 검색, 검사, 발행 후보 생성을 처리한다. adapters는 Telegram, tmux 기반 실행 주체, CLI binding처럼 환경과 닿는 구현을 담는다.


### 거절과 검증

CLI는 기본 adapter binding을 불러오지 못하면 중립 fallback을 두지만 해당 기능을 호출하면 capability 오류로 실패한다. Telegram listener는 일시 오류만 삼키고 그 밖의 예외는 다시 올린다. seat 실행 중 승인 창이 보이면 다음 메시지를 그대로 주입하지 않고 확인 표면으로 돌린다.


## 결정 기록


## 읽는 순서

1. 프로젝트 전체를 보려면 이 문서를 먼저 읽는다.
2. 엔진 경계를 보려면 [[Project/openarms/core/|core]]를 읽는다.
3. 바깥 채널과 실행 주체의 차이를 보려면 [[Project/openarms/adapters/|adapters]]를 읽는다.

## 링크

- [[Project/openarms/core/|core]] — 기록·검색·검사·발행 후보를 처리하는 엔진 층
- [[Project/openarms/adapters/|adapters]] — 외부 채널과 실행 주체를 연결하는 층
- [[Vocabulary/seat/pm|PM]] — 사람과 대화하는 창구
- [[Vocabulary/seat/kanban-manager|kanban manager]] — 기억을 대신 지는 기록·검문 역할
- [[Vocabulary/seat/|seat]] — openarms가 작업을 맡기는 실행 주체

## 갱신 이력
- 2026-07-11: 제품 정의 정본 반영 (decisions/20260711-product-definition.md).

- 2026-07-09: 주체 교정(판단을 옮기는 것은 seat들이지 도구가 아님) + kanban manager 능동 관찰 전환 판정 반영.
- 2026-07-09: 한 줄 요약의 독자 정의 교정 — 사람 전용이 아니라 사람과 에이전트(LLM)가 함께 읽는 지식 (유저 판정).
- 2026-07-09: 동작 흐름 도식 순수화 — 구조 명칭 노드를 행위 서술로 교체 (구조/흐름 혼용 교정).
- 2026-07-09: 주체 서술 복원 — PM·kanban manager·worker의 역할 문단과 도식의 kanban manager 노드 추가 (배우 없는 무대 교정).
- 2026-07-09: 회수 경로(memory의 기억 주입) 복원 — 붙잡는 절반만 그려져 있던 정체 왜곡 교정.
- 2026-07-09: taxonomy와 읽는 순서를 추가하고 거절·검증 흐름을 본문과 도식에 반영.
- 2026-07-12: 형제 낱장 엔티티 노트(openarms.md)를 이 문서로 대체 병합했다(탐색기 돌출 정리, 유저 지시).
- 2026-07-16: 충실예시 규격 점검 — 좌표 표·하위 목록이 실제 폴더(core, adapters)와 일치함을 확인, title이 이미 영어라 변경 없음.
- 2026-07-16: superseded 대상 참조를 current 후계로 교체, 본문 제목 중복 정리.
