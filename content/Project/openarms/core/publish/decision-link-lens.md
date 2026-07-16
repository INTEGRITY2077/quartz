---
type: "summary"
title: "결정 링크 관점"
tags:
  - "wiki-hygiene"
created: 2026-07-11
updated: 2026-07-16
status: "current"
revision: 1
---
## 한 줄 요약

[[Vocabulary/publish/wiki-note|wiki note]]에는 결정 사이 의미 관계만 보이고 자기 이력은 출처 계보로 분리한다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | 없음 |

## 본문



## 문제

자기 이력을 관계로 보이면 잘못된 지도가 생긴다. 정리·재작성으로 생긴 supersede 배관이 결정 간 의미 관계(예: `supports`, `contradicts`)와 같은 층에 섞이면, 지도 소비자가 "이 결정이 저 결정을 지지한다"와 "이 노트가 저 노트의 이전 버전이다"를 구분할 수 없다.

## 결정

의미 관계와 자기 이력을 분리한다. 의미 관계는 `## 연결` 절의 typed edge로, 자기 이력은 frontmatter의 `superseded_by` 필드로 각각 다른 경로를 통해 표현한다.

## 검증

경계 입력과 실패 입력을 나눠 결정이 유지되는지 확인한다. `hexolens.py:288`의 `_METADATA_PREDICATES` 제외 분기와 `hexolens.py:283`의 `skip_superseded=True` 인자가 이 경계를 코드로 강제한다. 이 저장소에서 `load_wiki_note_relations`를 직접 겨냥한 자동회귀 테스트 파일은 확인하지 못했다 — 근거 미확보로 보류.

## 링크

- [[Vocabulary/publish/wiki-node|위키노드]] — typed edge가 향하는 데이터 계약.

## 갱신 이력

- 2026-07-16: placeholder 좌표·유령 링크 교정, 근거 기반 본문 실질화.
- 2026-07-11: 오염된 주소와 서사 제목을 지식 단위로 정리하고 이전 문서를 대체했다.
