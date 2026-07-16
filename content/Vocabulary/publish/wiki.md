---
type: "concept"
title: "wiki"
tags:
  - "Vocabulary"
  - "publish"
created: 2026-07-09
updated: 2026-07-11
status: "current"
revision: 1
---
## 한 줄 요약

[[Vocabulary/publish/wiki|wiki]]는 링크된 문서를 계속 갱신하는 지식 표면이며 openarms에서는 `openarms wiki` 명령의 대상이다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 형제 | [[Vocabulary/publish/|publish]] · [[Vocabulary/publish/wiki-note|wiki-note]] · [[Vocabulary/publish/taxonomy|taxonomy]] |
| 하위 | 없음 |

## 뜻

일반 용어로 wiki는 여러 사람이 문서를 만들고 고치며 문서끼리 링크하는 지식 체계다. openarms에서는 로컬 note 저장소와 그 note를 읽고 쓰는 CLI 기능이 이 계층을 이룬다.

## 권위 참조

- [Wiki — Wikipedia](https://en.wikipedia.org/wiki/Wiki)

## 우리 계보

`wiki_dir`는 기본 wiki 위치를 계산하고 `note_path`는 주소를 안전한 markdown 경로로 바꾼다. CLI에는 `wiki search`, `wiki read`, `wiki list`, `wiki write`, `wiki quickstart`, `wiki enrich`, `wiki publish` 같은 하위 명령이 있다.

## 별칭

- 위키: 한국어 표기.
- 문서 저장소: 독자용 풀이.

## 링크

- [[Vocabulary/publish/wiki-note]] — wiki의 한 페이지 단위.
- [[Vocabulary/publish/taxonomy]] — note가 자기 위치를 설명할 때 쓰는 분류 체계.

## 갱신 이력


- 2026-07-11: 권위 참조 평문을 확인된 외부 링크로 보강.
- 2026-07-09: 용어 체계 정비 초안에서 CLI 명령 표면을 근거로 보강.
