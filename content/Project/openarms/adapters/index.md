---
type: "entity"
title: "adapters"
tags:
  - "openarms"
created: 2026-07-09
updated: 2026-07-09
revision: 1
status: "current"
---

## 한 줄 요약

adapters는 openarms의 엔진을 Telegram, tmux 창, [[Vocabulary/seat/provider|provider]]별 CLI 같은 실제 실행 환경에 붙이 내용은 연결 층이다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 형제 | [[Project/openarms/core/|core]] |

## 본문

adapters는 core가 직접 알 필요 없는 환경 차이를 감싼다. CLI binding은 기본 채널 이름과 환경 변수 이름을 Telegram 쪽으로 해석하고 media·edit·topic 작업을 구체 adapter 함수로 넘긴다. 실행 주체는 seats 하위에서 provider별 pane 동작과 reload 방식을 나눈다.

## 구조

```mermaid
flowchart TD
    C["core.cli"] --> B["adapters.cli_bindings"]
    B --> TG["telegram: Bot API·topic·listener"]
    B --> MT["telegram mtproto 보조"]
    TG --> TR["core.transport 계약"]
    B --> S["seats: tmux 기반 실행 주체"]
    S --> H["Hermes"]
    S --> CL["Claude Code"]
    S --> AG["Antigravity"]
```

### CLI binding

`DefaultCliBindings`는 provider label을 telegram으로 둔다. 환경 변수 이름은 `OPENARMS_TELEGRAM_...` 꼴로 만들고 Bot API·media·topic transport 호출을 Telegram adapter로 넘긴다.


### telegram

telegram 하위는 수신 listener, 주제 directory, Bot API 호출, media 처리, shortcut 처리, hygiene 실행을 나눠 둔다. listener는 getUpdates 한 사이클을 실행하고 offset, pending resend, burst 처리를 상태 파일에 남긴다.


### seats

seats 하위는 tmux pane에 입력하고 캡처하는 공통 base와 provider별 subclass를 둔다. Hermes, Claude Code, Antigravity는 busy 신호와 reload 방식이 서로 다르다.


## 읽는 순서

1. core와 환경의 접점을 보려면 `cli_bindings.py`를 먼저 본다.

## 링크

- [[Project/openarms/core/|core]] — adapter가 호출되는 안쪽 엔진 층

## 갱신 이력

- 2026-07-09: adapters 층 노트 초안 작성.
