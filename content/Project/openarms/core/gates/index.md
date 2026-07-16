---
type: "entity"
title: "gates"
tags:
  - "openarms"
created: 2026-07-09
updated: 2026-07-16
revision: 1
status: "current"
---
## 한 줄 요약

gates는 secret, platform vocabulary, surface text, decision content를 LLM 없이 검사하는 deterministic package다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| **위치** | [[Project/openarms/core/|core]] › **gates** |
| **하위** | `secrets.py` · `independence.py` · `text_quality.py` · `content_adequacy.py` |
| **커뮤니티** | 공개 전 검사이므로 [[Vocabulary/publish/wiki|wiki]] 산출, [[Vocabulary/transport/redact|redact]], [[Vocabulary/board/projection|projection]] 품질과 만난다 |

## 본문

gates는 출구 앞에서 실행되는 규칙 검사 package다. secret scan은 redacted preview만 남기고, independence scan은 core Python source의 platform vocabulary를 찾는다. text quality와 content adequacy는 표면 표현과 decision node 구조를 제한된 rule signal로 검사한다.

```mermaid
flowchart TD
    A["code / text / decision node"] --> B["secrets scan"]
    B --> C["independence scan"]
    C --> D["text quality scan"]
    D --> E["content adequacy scan"]
    E --> F["publish 또는 commit 판단 자료"]
```

### secret scan

`scan_text`는 bot token, generic API key, private key block pattern을 line 단위로 찾는다. finding에는 pattern, path, line, redacted preview만 들어간다.


### repository scan

`scan_repository`는 git tracked files를 대상으로 읽을 수 있는 text만 검사한다. `.session`과 `.session-journal` suffix는 session-file-ref finding으로 처리한다.


### core independence

`scan_core`는 `src/core` 아래 `.py` 파일을 훑고 forbidden vocabulary를 case-insensitive로 찾는다. 검사기 자신은 제외되고, 문자열을 나눠 붙이는 dispatch 형태도 별도로 탐지한다.


### surface text quality

`check_text`는 journey prose, softener, cliche, overclaim pattern을 찾아 `TextIssue` 목록을 반환한다. 결과는 match 위치와 주변 excerpt를 포함한다.


### content adequacy

`check_adequacy`는 problem, alternatives, outcome 절 길이, `rolled_up_to`를 제외한 edge 존재, source overlap, authority-coupling phrase를 rule로 검사한다. module docstring은 full semantic judgment를 주장하지 않는 작은 deterministic signal gate라고 범위를 제한한다.


## 링크


## 갱신 이력

- 2026-07-09: 전수 코드리뷰로 content adequacy의 edge 조건을 실제 코드의 `rolled_up_to` 제외 규칙으로 고쳤다.
- 2026-07-16: superseded 대상 참조를 current 후계로 교체, 본문 제목 중복 정리.
