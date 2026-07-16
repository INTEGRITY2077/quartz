---
type: "entity"
title: "transport"
tags:
  - "openarms"
created: 2026-07-09
updated: 2026-07-16
revision: 1
status: "current"
---
## 한 줄 요약

transport는 외부 channel adapter가 구현해야 하는 message, edit, [[Vocabulary/transport/telegram-thread|thread]], media handle, route 계약을 core 안에 정의하는 package다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | `contract.py` · `media.py` · `thread_ledger.py` · `routing.py` |

## 본문

transport는 platform adapter가 core와 만나는 interface다. `Transport` abstract class는 send, edit, create, rename, retire, list thread method를 요구한다. inbound media는 raw path가 아니라 opaque handle로 오고 route는 exact thread match를 먼저 본 뒤 chat-level fallback을 사용한다.

```mermaid
flowchart TD
    A["adapter"] --> B["Transport contract"]
    B --> C["OutboundMessage / InboundMessage"]
    C --> D["media handle sidecar"]
    B --> E["thread deletion ledger"]
    C --> F["routing to seat role"]
```

### contract

`ThreadRef`는 chat id와 optional thread id를 담는다. `OutboundMessage`는 thread, text, media paths를 담고 `InboundMessage`는 thread, sender, text, media handles를 담는다.


### transport interface

`Transport`는 send, edit message, create thread, rename thread, retire thread, list threads를 abstract method로 둔다. capability gap은 `CapabilityError`로 표현한다.


### media handle

`make_handle`은 hex digest에서 attachment media prefix handle을 만든다. `write_sidecar`는 digest JSON에 local path를 쓰고 `resolve_handle`은 sidecar 또는 `<digest>.bin`에서 engine 내부 path를 찾는다.


### thread deletion ledger

`record_deletion`은 deletion event를 append하고 stable ledger id를 반환한다. restore는 기존 event를 바꾸지 않고 restored event를 추가한다.


### routing

`resolve_route`는 duplicate consumer 검사를 먼저 실행하고 exact thread match를 찾은 뒤 chat-level fallback을 본다. match가 없으면 owner를 추측하지 않고 error를 낸다.


## 링크


## 갱신 이력

- 2026-07-16: superseded 대상 참조를 current 후계로 교체, 본문 제목 중복 정리.
