---
type: "concept"
title: "taxonomy"
tags:
  - "Vocabulary"
  - "publish"
created: 2026-07-09
updated: 2026-07-11
status: "current"
revision: 1
---

## 한 줄 요약

[[Vocabulary/publish/taxonomy|taxonomy]]는 지식과 코드 항목을 어디에 둘지 정하는 분류 체계다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 형제 | [[Vocabulary/publish/|publish]] · [[Vocabulary/publish/wiki|wiki]] · [[Vocabulary/publish/wiki-note|wiki-note]] |
| 하위 | 없음 |

## 뜻

일반 용어로 taxonomy는 항목을 계층과 범주로 나누는 분류 체계다. openarms에서는 코드 tree, note 좌표, 지도 dataset의 기준 축으로 쓰인다.

## 권위 참조

- [Taxonomy — Wikipedia](https://en.wikipedia.org/wiki/Taxonomy)

## 우리 계보

`build_code_tree`는 `src` 아래 Python 파일 경로에서 tree를 만들고 `load_repo_taxonomy`는 별도 taxonomy 파일의 형식을 검사한다. `lens_data`는 tree의 경로를 따라 regions와 tiles를 계산하므로 지도 표면은 taxonomy와 같은 구조를 읽는다.

## 별칭

- 분류 체계: 독자용 풀이.
- taxonomy: 대화체 표기.

## 링크

- [[Vocabulary/publish/wiki-note]] — taxonomy 좌표를 담는 문서 단위.
- [[Vocabulary/publish/wiki]] — taxonomy가 읽히는 문서 표면.

## 갱신 이력

- 2026-07-11: 권위 참조 평문을 확인된 외부 링크로 보강.
- 2026-07-09: 용어 체계 정비 초안에서 코드 tree와 지도 dataset 근거를 연결.
