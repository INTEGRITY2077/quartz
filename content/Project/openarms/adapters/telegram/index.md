---
type: "entity"
title: "telegram"
tags:
  - "openarms"
created: 2026-07-09
updated: 2026-07-09
revision: 1
status: "current"
---

## 한 줄 요약


## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | listener · topics · bot_api · media · shortcuts · board_hygiene · recall_inject · scrub · mtproto |

## 본문


주제 작업은 `TelegramTransport`가 맡는다. 일반 message 송신, media 송신, forum topic 생성·이름 변경·삭제, thread 목록 읽기를 registry 파일과 Bot API 호출로 처리한다. lane skeleton thread는 삭제하지 않고 거절한다.

## 동작 흐름

```mermaid
flowchart TD
    A["getUpdates"] --> B["message 추출"]
    B --> C["shortcut 처리"]
    C --> D["승인 대기 확인"]
    D --> E["burst 병합"]
    E --> F["seat 주입 text"]
    F -->|성공| G["delivered update 기록"]
    F -->|실패| P["pending_resends"]
    T["TelegramTransport"] --> M["send/edit/media"]
    T --> R["registry threads"]
    T --> X["retire 거절: lane skeleton"]
```

### single consumer

`acquire_consumer_lock`는 bot id별 pid 파일을 만들고 살아 있는 다른 pid가 있으면 False를 반환한다. `run_consumer`는 이 값이 False일 때 RuntimeError를 내고 polling을 시작하지 않는다.


### pending resend와 burst

listener는 pending resend를 먼저 재시도하고 저장한 뒤 polling을 진행한다. 같은 thread의 빠른 메시지는 하나로 합치고 trailing burst 대기 시간이 있으면 다음 poll로 미룬다.


### topic transport

`TelegramTransport.send`는 thread id가 있으면 `message_thread_id`를 넣는다. topic 생성·이름 변경·삭제는 Bot API가 400으로 막히는 경우 owner MTProto 보조 경로로 넘어갈 수 있고 lane skeleton 이름은 retire 전에 거절된다.


## 읽는 순서

1. 수신 lifecycle은 `listener.py`의 `run_consumer`를 읽는다.
2. thread와 송신 계약은 `topics.py`의 `TelegramTransport`를 읽는다.
3. media와 Bot API 세부는 `media.py`, `bot_api.py`를 뒤에 읽는다.

## 링크

- [[Project/openarms/adapters/|adapters]] — 이 층의 부모

## 갱신 이력

- 2026-07-09: Telegram adapter 층 노트 초안 작성.
