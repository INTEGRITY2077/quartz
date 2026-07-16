---
type: "summary"
title: "context 격리 경계"
tags:
  - "wiki-hygiene"
created: 2026-07-11
updated: 2026-07-16
status: "current"
revision: 1
---
## 한 줄 요약

context 처리 격리와 대화 표면의 가시성은 서로 다른 경계다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | 없음 |

## 본문


승인된 결정 문서(`decisions/2026-06-24-context-outsourcing-isolation-and-surface.md`)는 이 경계를 명시적으로 두 축으로 나눈다: I1(worker-context 처리 격리, 어떤 토큰이 어느 seat의 판을 채우는가)과 I2(사람 눈에 보이는 표면의 정돈/사생활). 이 결정은 DM과 그룹 표면 모두에서 I1이 owner_role 라우팅 게이트로 동일하게 보장되며, 표면 형태(DM 대 그룹) 선택은 I2에만 영향을 준다고 확정했다(accepted, 2026-06-24).

## 문제

표면 형태를 처리 격리 조건으로 오해하면 경계가 뒤섞인다. 위 결정 문서가 기록한 실제 사고: "그룹에서는 스레드 격리가 불가능하니 context-outsourcing 격리도 불가능하다"는 판단이 I1과 I2를 하나로 합쳐 DM 리스너를 정지시켰다. 실제로는 I1이 그룹에서도 동일하게 보장되는 별도 소유권 게이트 문제였다.

## 결정

소유권 검사와 표면 정책을 분리한다. `Transport`/`ThreadRef`는 표면 주소만 다루고, `resolve_route`/owner_role 게이트가 처리 격리를 별도로 보장한다.

## 검증

경계 입력과 실패 입력을 나눠 결정이 유지되는지 확인한다. `routing.py:36-43`의 중복 소비자 검사와 `routing.py:33`의 미매치 fail-closed 분기가 이 경계를 코드로 강제한다. 이 저장소에서 `resolve_route`를 직접 겨냥한 자동회귀 테스트 파일은 확인하지 못했다 — 근거 미확보로 보류.

## 링크

- [[Vocabulary/transport/telegram-thread|thread]] — 이 노트가 다루는 표면 주소 단위.
- [[Vocabulary/transport/dedup|dedup]] — 같은 transport 패키지의 이웃 개념(송신 중복 검사).

## 갱신 이력

- 2026-07-16: placeholder 좌표·유령 링크 교정, 근거 기반 본문 실질화.
- 2026-07-11: 오염된 주소와 서사 제목을 지식 단위로 정리하고 이전 문서를 대체했다.
