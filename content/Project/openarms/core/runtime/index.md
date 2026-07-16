---
type: "entity"
title: "runtime"
tags:
  - "openarms"
created: 2026-07-09
updated: 2026-07-16
revision: 1
status: "current"
---
## 한 줄 요약

runtime은 openarms의 경로, environment, JSON config, 설치 home skeleton을 해석하는 core package다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | `paths.py` · `env.py` · `config.py` · `install.py` |

## 본문

runtime은 code가 filesystem과 configuration을 만나는 좁은 경계다. `paths.py`는 state와 decision directory를 environment 우선으로 해석하고 `env.py`는 알려진 `OPENARMS_` key와 값 shape를 검사한다. `config.py`는 JSON top-level key를 제한하고 `install.py`는 home 아래 directory skeleton만 만든다.

```mermaid
flowchart TD
    A["environment"] --> B["env.py validation"]
    B --> C["paths.py state / decision dir"]
    D["config json"] --> E["config.py key validation"]
    F["install command"] --> G["install.py home skeleton"]
```

### path 해석

`state_dir`와 `decision_dir`는 각각 `OPENARMS_STATE_DIR`, `OPENARMS_DECISION_DIR` 값을 먼저 보고 없으면 home 아래 기본 경로를 쓴다. 두 함수 모두 `path_from_env`를 거친다.


### environment validation

`validate_runtime_env`는 명시된 env mapping을 받을 때 알려지지 않은 `OPENARMS_` key를 거부한다. 알려진 key 값은 blank와 NUL을 허용하지 않는다.


### config loading

`load_config`는 JSON 파일을 읽고 root가 object인지 확인한다. top-level key는 `bindings`, `transport`, `publish`만 허용한다.


### install scaffold

`openarms_home`은 `OPENARMS_HOME`이 있으면 그 값을 쓰고 없으면 `Path.home() / ".openarms"`를 반환한다. `scaffold_openarms_home`은 credentials, config, [[Vocabulary/publish/wiki|wiki]], raw, vault, decisions, seats, projects, logs, state, tmp, backups directory를 만들고 sensitive directory 권한을 0700으로 맞춘다.


### project scope directory

`project_scope_dir`는 project root의 절대경로를 escape하고 sha256 prefix를 붙여 `home/projects` 아래 directory를 만든다.


## 링크


## 갱신 이력

- 2026-07-16: superseded 대상 참조를 current 후계로 교체, 본문 제목 중복 정리.
