---
type: "summary"
title: "관찰 틱 검증"
tags:
  - "wiki-hygiene"
created: 2026-07-11
updated: 2026-07-16
status: "current"
revision: 1
---
## 한 줄 요약

관찰 틱은 후보 생성(저장 전이)과 라이브 게시 표시를 따로 검증한다. p6 계열 카드는 저장 전이(접수→진행→검증→완료)는 성공했지만, 라이브 메시지 편집은 Telegram 400으로 실패한 반례를 함께 남겼다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | 없음 |

## 본문

관찰 경로 검문 검증은 접수 레인에 놓인 p6 카드가 관찰 틱에 의해 발견되고, 이후 KM 구역의 진행·검증·완료 기록으로 이어지는지 확인한 카드다. 시작 카드는 "오늘 새로 단 관찰 틱이 접수 카드를 스스로 잡는지 확인해야 함"을 문제로 삼고, 접수에만 올려 둔 뒤 감지 여부를 보도록 설계됐다.



## 문제

- 관찰 틱이 접수 레인의 새 흔적을 스스로 잡는지 확인해야 했다.
- 수동 인수만으로는 관찰 틱이 동작한다는 증거가 되지 않는다.
- 접수 메시지를 이동 pointer로 바꾸는 라이브 편집 경로가 실제 환경에서 실패할 수 있었다.
- 저장 성공과 화면 성공을 하나로 보면 실패 위치를 구분할 수 없다.

## 결정

- p6 계열은 관찰 틱 감지와 KM 인수의 성공 사례로 보관한다.
- 결론은 "저장 전이는 성공, 라이브 compact edit는 Telegram 400으로 실패"로 나눈다.
- 관계는 나이테로 보존한다: p6 → p6-progress → p6-progress-verify → p6-progress-verify-accepted → p6-2.
- 핵심 edge는 `current_for:intake-msg-575`, `supersedes:p6-progress`, `supersedes:p6-progress-verify`, `rolled_up_to:p6-progress-verify-accepted`, `supersedes:p6-progress-verify-accepted`다.
- 후보 생성과 저장 전이와 표시 결과를 따로 검증한다.

## 검증

- p6-progress가 생성되어 접수 카드 p6를 진행 기록으로 이어 받았다.
- p6-progress-verify가 `current_for:intake-msg-575`와 `supersedes:p6-progress`를 보존했다.
- p6-progress-verify-accepted가 완료 결론과 반례를 보존했다.
- p6-2가 accepted 상태의 정리 결과로 남았다.
- 반례: Telegram 400 때문에 라이브 compact edit는 실패했다.
- 경계 입력과 실패 입력을 나눠 결정이 유지되는지 확인한다.

## 링크


## 갱신 이력

- 2026-07-10: p6 계열 카드 나이테와 edge, 결론, 반례를 summary note로 등재.
- 2026-07-11: 오염된 주소와 서사 제목을 지식 단위로 정리하고 이전 문서를 대체했다.
- 2026-07-16: placeholder 좌표·유령 링크 교정, 근거 기반 본문 실질화.
