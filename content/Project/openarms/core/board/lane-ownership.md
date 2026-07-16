---
type: "summary"
title: "레인 소유권"
tags:
  - "wiki-hygiene"
created: 2026-07-11
updated: 2026-07-16
status: "current"
revision: 1
---
## 한 줄 요약

접수·결정제안 lane은 Hermes 얼굴로, 진행·검증·완료·보관 lane은 kanban manager 전용 얼굴 `〔KM〕`로 남긴다. kanban manager의 관찰 대상은 대화 전체가 아니라 표면에 남은 흔적이다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | 없음 |

## 본문


전제가 하나 있다 — PM이 업무 흔적을 자기 스레드에 남겨야 관찰할 대상이 생긴다. 판정 당시의 결함은 PM이 흔적을 남기지 않아 관찰 대상 자체가 없는 것이었다. DM 스레드는 기능 제한이 있어 자유로운 그룹채팅 lane이 기록면이 된다.

추가로, 보드 기록은 어느 seat의 일을 거쳤는지 읽혀야 한다. 접수와 결정제안은 Hermes가 사용자와 DM 스레드에서 주제를 개발한 뒤 결정 흔적을 남기는 영역이다. 진행, 검증, 완료, 보관은 kanban manager가 흐름을 평가하고 고쳐 쓰는 영역이다. 따라서 진행부터 보관까지의 보드 메시지는 kanban manager 전용 발신 seat 얼굴 `〔KM〕`로 남긴다. Hermes가 진행 이후 lane에 자기 얼굴로 기록을 남기면 구역 위반으로 보고, kanban manager가 자기 얼굴로 다시 세우거나 대체한다.


## 동작 흐름

```mermaid
flowchart TD
    A["PM이 자기 DM 스레드에서 유저와 주제를 디벨롭한다"] --> B["Hermes 얼굴로 접수·결정제안 lane에 결정 흔적을 남긴다"]
    B --> C["kanban manager가 접수의 흔적을 받아 요리한다"]
    C --> D["KM 얼굴로 진행·검증·완료 lane에서 고쳐 쓰며 흐름을 평가한다"]
    D --> E["`〔KM〕` 얼굴로 보관 처리와 wiki note 주소를 남긴다"]
```

## 레인별 얼굴

| lane 권역 | 기록 얼굴 | 책임 |
|---|---|---|
| 접수 | Hermes | DM 스레드에서 개발된 결정 흔적을 남긴다. |
| 결정제안 | Hermes | 아직 확정 전인 선택지를 남긴다. |
| 진행 | `〔KM〕` kanban manager | 접수된 결정을 실행 흐름으로 고쳐 쓴다. |
| 검증 | `〔KM〕` kanban manager | 근거와 완료 조건을 확인한다. |
| 완료 | `〔KM〕` kanban manager | 완료 판정을 남긴다. |
| 보관 | `〔KM〕` kanban manager | 정리한 결과를 wiki note에 적재하고 `노트: <주소>`를 남긴다. |

## 문제

- kanban manager가 PM 대화 전체를 추적하는 구조는 부담이 크고, PM 의사결정에 개입할 여지를 만든다.
- PM이 업무 흔적을 스레드에 남기지 않아 관찰 대상이 비어 있었다.
- 보드 카드 헤더가 모두 PM처럼 보이면, 실제로 어느 seat가 진행·검증·보관을 수행했는지 구분되지 않는다.
- 여러 역할이 같은 단계에 쓰면 기록 주체가 흐려진다.

## 결정

- 접수·결정제안 lane은 Hermes의 기록면이다. 나머지 lane(진행·검증·완료·보관)은 kanban manager의 작업면이다.
- kanban manager는 Hermes의 의사결정 과정에 영향을 끼치지 않는다 — 결정들을 고쳐 쓰고 또 고쳐 쓰며 흐름을 평가하고, 보관 처리를 wiki note로 적재한다.
- PM은 자기 DM 스레드 관리와 업무 흔적 남기기에 책임진다. 흔적이 곧 관찰 대상이므로, kanban manager는 모든 대화를 추적할 필요가 없다.
- 진행·검증·완료·보관 lane 송신은 kanban manager 전용 얼굴 `〔KM〕`로 남긴다. 운영 호출은 KM 전용 CLI인 `oa-km`을 사용해 같은 규칙을 적용한다.
- 중복 note `kanban-bot-seat-face-rule`의 내용(actor marker와 KM 전용 발신 seat 규칙)은 이 note로 흡수했다.
- 단계별 기록 주체를 분리한다.

## 검증

- 표기 검사: wiki_lint 위반 0 확인 대상.
- 판정자: 사용자 (2026-07-09, PM DM).
- 경계 입력과 실패 입력을 나눠 결정이 유지되는지 확인한다.

## 기각한 대안

- 전체 대화 tee 관찰: 추적 부담이 크고 PM 불개입 원칙과 긴장 — 창구를 접수 lane으로 좁히는 쪽을 택했다.
- 현행 유지(혼용): PM이 카드·레인을 직접 만지는 사고가 실측됐으므로 기각.
- `kanban-bot-seat-face-rule`을 별도 기준 note로 유지: 기존 레인 소유권 판정과 내용이 겹치므로 기각하고 이 note에 흡수한다.

## 링크


## 갱신 이력

- 2026-07-09: 판정 등재 — 관찰 창구를 접수 lane으로, lane 소유권을 역할별로 분할. actor marker와 `〔KM〕` 전용 발신 seat 규칙을 흡수하고, 중복 note `kanban-bot-seat-face-rule`을 supersede 처리.
- 2026-07-10: 동작 흐름 mermaid 라벨의 wiki link를 제거하고, 관계 link는 도식 밖 문장으로 이동.
- 2026-07-11: 오염된 주소와 서사 제목을 지식 단위로 정리하고 이전 문서를 대체했다.
- 2026-07-16: placeholder 좌표·유령 링크 교정, 근거 기반 본문 실질화.
