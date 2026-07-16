---
title: "PM to KM 단회 인계 계약"
type: summary
revision_id: "rev-513b31d854b9f914319d45b2"
slug: "pm-km-single-handoff-poc"
project: "openarms"
path: "pm-km-single-handoff-poc.md"
aliases:
  - "단회 인계"
admission_state: admitted
lifecycle_state: "active"
current: true
valid_from: "2026-07-15"
recorded_at: "2026-07-14T18:43:48Z"
content_hash: "sha256:640b270cbcc63dcb5b4df58349865dca970b0e3d393bec6a3d990c69e092705d"
evidence_refs:
  - "transcript_digest:sha256:ea22b8ea9b9e62a8bee4b7fe7befe1c8d4cd295fb5c9aff85ae4a8f631de0467"
provenance_ref: "surface:7513036399/dm/6129"
transcript_digest: "sha256:ea22b8ea9b9e62a8bee4b7fe7befe1c8d4cd295fb5c9aff85ae4a8f631de0467"
unknowns: []
sensitivity: "internal"
issuer: "openarms/km-admission"
signature: null
revision: 1
status: "superseded"
---

# PM to KM 단회 인계 계약

## 한 줄 요약

PM은 동일 원문을 durable inbox에 한 번만 인계하고 같은 사슬에서 종료한다. 원문 좌표와 SHA-256 지문을 보존해 요청 계보와 추적성을 지킨다. KM은 접수 레인을 적용한 뒤 현재 소유자, 첫 행동, 확인된 증거, 다음 행동을 자기 칸반 표면에 기록한다.

## 본문

PM은 동일 원문을 durable inbox에 한 번만 인계하고 같은 사슬에서 종료한다. 원문 좌표와 SHA-256 지문을 보존해 요청 계보와 추적성을 지킨다. KM은 접수 레인을 적용한 뒤 현재 소유자, 첫 행동, 확인된 증거, 다음 행동을 자기 칸반 표면에 기록한다.

## 근거

- `transcript_digest:sha256:ea22b8ea9b9e62a8bee4b7fe7befe1c8d4cd295fb5c9aff85ae4a8f631de0467`

## 적용 범위와 미확인

- 적용 범위: `openarms/board`
- admission 시점에 해결되지 않은 미확인 사항 없음

## 계보

- 사건 유형: `new`
- 선행 지식 없음
