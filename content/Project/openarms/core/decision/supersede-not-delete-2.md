---
title: supersede-not-delete — 최신화는 삭제가 아니라 대체
type: summary
tags:
  - "promoted-decision"
  - "권역/decision"
created: 2026-07-08
updated: 2026-07-08
status: "superseded"
revision: 1
---

## 한 줄 요약

supersede-not-delete — 최신화는 삭제가 아니라 대체: 낡은 결정을 삭제하지 않고, 새 결정이 그것을 대체했다고 표시한다. 옛 결정에는 대체한 새 결정 주소를, 새 결정에는 대체한 옛 결정 연결을 붙인다. 표면은 append-only 원본의 projection이며, 검색 기본값에서는 대체된 것을 뒤로 밀되 계보는 링크로 남긴다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | 없음 |

## 본문

supersede-not-delete — 최신화는 삭제가 아니라 대체은 지식이 낡으면 흔히 그 기록을 지운다. 하지만 지우면 과거에 왜 그렇게 판단했는지, 어떤 시행착오를 거쳤는지가 사라진다. 표면(칸반 카드)만 보고 이전 기록을 파괴하면 시간축과 참조가 함께 증발하는 문제를 다루는 개념이다.

## 왜 중요한가


## 문제

지식이 낡으면 흔히 그 기록을 지운다. 하지만 지우면 과거에 왜 그렇게 판단했는지, 어떤 시행착오를 거쳤는지가 사라진다. 표면(칸반 카드)만 보고 이전 기록을 파괴하면 시간축과 참조가 함께 증발한다.

## 결정

# supersede-not-delete — 최신화는 삭제가 아니라 대체
낡은 결정을 삭제하지 않고, 새 결정이 그것을 대체했다고 표시한다. 옛 결정에는 대체한 새 결정 주소를, 새 결정에는 대체한 옛 결정 연결을 붙인다. 표면은 append-only 원본의 projection이며, 검색 기본값에서는 대체된 것을 뒤로 밀되 계보는 링크로 남긴다.

## 기각한 대안

낡은 결정을 즉시 삭제하는 방법은 되돌릴 수 없고 역사를 파괴해 기각했다. 표시 없이 덮어쓰는 방법은 어느 것이 유효한지 계산할 수 없어 기각했다.

## 검증

삭제 대신 대체 체인이 시행착오 타임라인이 되어, 현재 유효 결정과 과거 판단을 둘 다 조회할 수 있음을 확인했다.

## 링크


## 갱신 이력

- 2026-07-08: 결정 노드 `supersede-not-delete-2`에서 배경지식0 wiki note와 위키노드 메타데이터를 생성했다.

## 부록 (유도 데이터)

아래는 기계가 자동으로 붙인 출처·연결 기록입니다. 사람은 읽지 않고 넘어가도 됩니다.

- 노드 아이디(node_id): `node-f1c920c2831e4aad9b2fc7841404754f`
- 상태(status): `accepted`
- 기계 연결(typed_link): `condenses` → `supersede-not-delete-progress-verify-accepted` (종류=hierarchical, 확신도=1.0)
- 기계 연결(typed_link): `supersedes` → `supersede-not-delete-progress-verify-accepted` (종류=hierarchical, 확신도=1.0)
- 기계 연결(typed_link): `depends_on` → `node-id-2` (종류=lateral, 확신도=1.0)
