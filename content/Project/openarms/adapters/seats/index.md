---
type: "entity"
title: "seats"
tags:
  - "adapters"
created: 2026-07-09
updated: 2026-07-16
revision: 1
status: "current"
---

## 한 줄 요약


## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| **위치** | [[Project/openarms/|openarms]] › [[Project/openarms/adapters/|adapters]] › **seats** |
| **하위** | `tmux_seat.py` · `approval.py` · `skill_deploy.py` · `kanban_manager_summon.py` · `hygiene_tick.py` · `km_wake.py` · `launch.py` · `watchdog.py` · `hermes/` · `claude_code/` · `codex/` · `antigravity/` |
| **커뮤니티** | [[Vocabulary/seat/|seat]] |

## 본문


## 구조

```mermaid
flowchart TD
    C["core.seat.contract<br/>Seat interface"] --> T["tmux_seat.py<br/>pane submit / collect"]
    T --> H["hermes bridge"]
    T --> CC["claude_code bridge"]
    T --> A["antigravity bridge"]
    C --> HH["hermes headless<br/>ProcessSeat"]
    S["core seat skills manifest"] --> D["skill_deploy.py<br/>canon to runtime copy + verify"]
    P["provider pane capture"] --> AP["approval.py<br/>blocking prompt parse"]
    R["role config + seat registry"] --> K["kanban_manager_summon.py<br/>window + thread + seat"]
```

### tmux seat base

`TmuxSeat`는 하나의 tmux pane을 seat 실행면으로 다룬다. 제출 전에는 busy signature를 확인하고 prompt 준비 상태를 기다린 뒤 `C-u`, literal prompt, Enter 순서로 보낸다. 제출 뒤에는 짧은 grace window 안에 busy evidence가 보이지 않으면 `SubmitLostError`를 낸다.


### provider bridge

Hermes, Claude Code, Antigravity bridge는 같은 `TmuxSeat` base를 쓰되 각 CLI의 busy/done/ready signature와 reload 방식을 따로 둔다. Hermes는 `msg=interrupt` 같은 상태바 신호와 `--continue` respawn 경로를 사용하고, Claude Code는 `/clear`를 보내 project instruction을 다시 읽게 한다. Antigravity는 필요하면 canon skill을 설치 위치에 배포한 뒤 pane을 respawn한다.


### approval prompt

`approval.py`는 provider pane에 뜬 번호 선택 prompt를 구조화한다. footer와 option pattern을 읽어 `ApprovalPrompt`를 만들고, 사람의 답을 정확히 하나의 visible option으로 해석할 때만 번호를 반환한다. 알 수 없는 blocking UI는 opaque 상태로 surface에 올려 seat 화면 확인을 요구한다.


### skill deploy

`skill_deploy.py`는 core-owned skill source를 runtime seat skill directory로 복사하고 sha256으로 설치본을 검증한다. bundle 배포는 manifest의 `seat_scope`를 보고 해당 seat에 맞는 skill만 고른다. 설치 대상이 git worktree 안이면 runtime copy가 source처럼 보이는 것을 막기 위해 거부한다.


### kanban manager summon

`kanban_manager_summon.py`는 role config와 seat registry를 받아 kanban manager 창과 thread 요청을 만든다. provider는 PM seat spec에서 상속하고, 비어 있거나 알 수 없는 provider binding은 error로 멈춘다. provider 이름은 Hermes, Claude Code, Antigravity seat class로 좁혀진다.


### headless Hermes

`HermesHeadlessSeat`는 pane 없이 `ProcessSeat` 계약으로 Hermes를 한 번 실행한다. prompt는 `hermes -z <prompt>` argv로 들어간다.


## 링크

- [[Vocabulary/seat/provider]] — bridge가 갈라지는 CLI 제품 축
- [[Vocabulary/seat/kanban-manager]] — summon helper가 여는 역할
- [[Vocabulary/publish/wiki-note]] — 이 초안이 들어갈 문서 단위

## 갱신 이력
