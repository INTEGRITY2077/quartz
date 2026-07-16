---
title: wiki note 연결 = 결정-간 하이퍼링크 렌즈
type: summary
tags:
  - "promoted-decision"
  - "권역/enrichment"
created: 2026-07-08
updated: 2026-07-11
status: "superseded"
revision: 1
---

## 한 줄 요약

wiki note 연결 = 결정-간 하이퍼링크 렌즈: 연결 섹션은 결정-간 의미 엣지(depends_on/supersedes/refines 등)만 `[[위키링크]]`로 렌더하고, 자기계보 엣지는 provenance로 분리한다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | 없음 |

## 본문

[[Vocabulary/publish/wiki|wiki]] note 연결 = 결정-간 하이퍼링크 렌즈은 wiki note의 typed 엣지를 전부 연결로 렌더하면 자기계보(정리 전신) 배관까지 지식관계처럼 보여 HexoMap 그래프가 오도되고 영구 미해결 dangling 링크가 생긴는 문제를 다루는 개념이다.

## 왜 중요한가


## 문제

wiki note의 typed 엣지를 전부 연결로 렌더하면 자기계보(정리 전신) 배관까지 지식관계처럼 보여 HexoMap 그래프가 오도되고 영구 미해결 dangling 링크가 생긴다.

## 결정

# wiki note 연결 = 결정-간 하이퍼링크 렌즈
연결 섹션은 결정-간 의미 엣지(다른 결정 노트를 가리키는 depends_on/supersedes/refines 등)만 `[[위키링크]]`로 렌더하고, 자기계보 엣지는 provenance로 분리한다.

## 기각한 대안

전부 렌더(배관을 지식관계로 오도, dangling 링크 양산)와 전부 숨김(결정 간 관계 소실) 둘 다 기각.

## 검증

supersede-not-delete가 node_id에 의존하는 실엣지 1건이 Quartz에서 href=./node-id-2 로 해석되고, self-lineage bullet 0, 330 passed (commit 7133187).

## 링크


## 갱신 이력

- 2026-07-08: 결정 노드 `wiki-link-lens`에서 배경지식0 wiki note와 위키노드 메타데이터를 생성했다.

- 2026-07-11: 사용자 노출 제품·UI 명칭을 HexoMap으로 교정하고 내부 호환 식별자는 코드 경로로만 유지했다.

## 부록 (유도 데이터)

아래는 기계가 자동으로 붙인 출처·연결 기록입니다. 사람은 읽지 않고 넘어가도 됩니다.

- 노드 아이디(node_id): `node-c5f9ba458fc748ff851595decb13e1ec`
- 상태(status): `accepted`
- 기계 연결(typed_link): `condenses` → `card-0b19e2680cd5-progress-verify-accepted` (종류=hierarchical, 확신도=1.0)
- 기계 연결(typed_link): `supersedes` → `card-0b19e2680cd5-progress-verify-accepted` (종류=hierarchical, 확신도=1.0)
- 기계 연결(typed_link): `depends_on` → `node-id-2` (종류=lateral, 확신도=1.0)
