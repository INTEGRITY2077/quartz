---
title: 그래프 클러스터링 기준 = 코드 몰드(권역)
type: summary
tags:
  - "promoted-decision"
  - "권역/enrichment"
created: 2026-07-08
updated: 2026-07-10
status: "superseded"
revision: 1
---

## 한 줄 요약

권역 태그는 enrichment가 [[Vocabulary/publish/wiki-note|wiki note]] frontmatter에 붙이는 코드 책임 표식이며, 현재 publish 경로는 노트를 복사하고 Quartz build를 실행할 뿐 Quartz가 별도 클러스터를 생성한다고 쓰면 안 된다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| **하위** | 없음 |
| **커뮤니티** | [[Vocabulary/publish/taxonomy|taxonomy]]와 HexoLens 권역 계산이 만나는 판정 page |

## 본문

이전 서술은 “enrichment가 각 wiki note에 권역 태그를 부여하고 Quartz가 그 태그로 클러스터를 생성한다”라고 적었다. 코드 대조 결과 앞부분은 맞고 뒷부분은 과장이다. 코드 몰드 기준 자체는 유지한다. 다만 “Quartz가 클러스터를 생성한다”가 아니라 “enrichment가 권역 태그를 기록하고, 헥소렌즈/그래프 쪽 계산이 코드 책임 권역을 사용한다”라고 말해야 한다.

## 문제


## 결정

- 정정 전: 코드 몰드 태그를 Quartz가 클러스터 생성에 사용한다고 설명했다.
- 정정 후: 코드 몰드 태그는 wiki note의 분류와 그래프 탐색 힌트이며, 공개 page publish는 Quartz build를 통과해 노트를 웹 표면에 비춘다. 군집/권역 계산은 헥소렌즈 scene 생성 코드에서 별도로 다룬다.

## 검증


## 링크

- [[Vocabulary/publish/taxonomy]] — 권역과 분류 좌표를 설명하는 용어.

## 갱신 이력

- 2026-07-08: 결정 노드 `hexlens-cluster-by-code-mold`에서 배경지식0 wiki note와 위키노드 메타데이터를 생성했다.
- 2026-07-09: 발행 전 표기 검사 기준에 맞춰 금지 한자어, 잘못된 절 이름, 본문 음역어를 제거했다.
- 2026-07-10: 형 v1 §2.4에 맞춰 summary 판정 page 슬롯으로 재배열했다.
