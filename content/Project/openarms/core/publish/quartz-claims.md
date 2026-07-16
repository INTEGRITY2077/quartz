---
type: "summary"
title: "Quartz 설명 경계"
tags:
  - "wiki-hygiene"
created: 2026-07-11
updated: 2026-07-16
status: "current"
revision: 1
---
## 한 줄 요약

Quartz는 문서를 발행하지만 지식 관계와 분류를 만들지는 않는다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | 없음 |

## 본문



## 문제

발행 도구의 책임을 넓히면 설명이 왜곡된다. 이 노트가 대체하는 이전 서술(`quartz-오기재-정정-전수대조`)은 "enrichment가 권역 태그를 붙이고 Quartz가 그 태그로 클러스터를 생성한다"라고 적었으나, 전수대조 결과 뒷부분은 코드에 없는 과장이었다. `oa wiki publish` 경로에는 별도 "Quartz 클러스터 생성" 단계가 없다.

## 결정

관계 계산과 발행 책임을 분리한다. Quartz는 파일 복사 + `quartz build`만 맡고, 분류 태그는 enrichment가, 관계·타일 계산은 hexolens가 맡는다.

## 검증


## 링크

- [[Vocabulary/publish/wiki|wiki]] — Quartz가 발행하는 표면.

## 갱신 이력

- 2026-07-16: placeholder 좌표·유령 링크 교정, 근거 기반 본문 실질화.
- 2026-07-11: 오염된 주소와 서사 제목을 지식 단위로 정리하고 이전 문서를 대체했다.
