---
type: "summary"
title: "송신 재시도 안전"
tags:
  - "wiki-hygiene"
created: 2026-07-11
updated: 2026-07-16
status: "current"
revision: 1
---
## 한 줄 요약

media 송신 실패는 [[Vocabulary/transport/dedup|dedup]] 원장에 기록을 남기지 않는다 — 원장 기록은 `bindings.send_media` 호출이 실제로 끝난 뒤에만 이뤄진다. 그렇지 않으면 실패한 첫 시도가 먼저 원장에 남아, 토큰을 복구한 뒤의 정상 재시도가 "성공처럼 보이는" `deduped=True` 응답으로 조용히 스킵된다.

## [[Vocabulary/publish/taxonomy|taxonomy]]

| | |
|---|---|
| 하위 | 없음 |

## 본문

2026-07-09~10에 진행된 "송신 계열 병합" 코드리뷰(`p10-p11-5.md`)는 정책 병합분(스킬 정책 변경만 포함, 송신·삭제 경로 미개방)은 라이브 검증으로 유지했지만, 송신 병합분에서 media send 중복 억제 기록이 실제 Telegram 송신 성공 **전에** 남는 결함을 발견했다.

## 문제

재현은 토큰을 제거한 상태에서 같은 파일과 caption으로 1차 media send를 호출해 `missing_bot_token` 실패를 만들고, 그 직후 토큰을 복구해 같은 요청을 재시도하는 방식이었다. 이때 재시도가 `deduped=True`로 처리되며 `bindings.send_media` 호출 수가 0회로 남았다 — 사용자는 성공처럼 보이는 중복 억제 응답을 받지만 실제 첨부는 한 번도 전송되지 않는 송신 유실 위험이 확인됐다.

## 결정

- 정책 병합분은 유지한다(실제 송신·삭제 경로를 열지 않으므로).
- 송신 병합분은 dedup 원장 기록 시점을 `bindings.send_media` 성공 이후로 옮기고, 실패 경로에서는 원장을 남기지 않도록 수정한 뒤 유지한다.
- 전체 롤백(정책 병합분·송신 병합분 전체를 되돌리는 것)은 정상 기능까지 잃는 과잉 대응이므로 기각한다.

## 현재 코드의 집행 지점


```
envelope = _prepare_outbound_envelope(..., dedup_prefix=f"media:{kind}:{content_hash}:", ...)
if envelope.deduped:
    return {"ok": True, "deduped": True, "kind": kind}
...
result = bindings.send_media(envelope.token, kind, payload, file_path=str(path))
_pm_reply_recent_record(envelope.dedup_key, chat_id=chat_id, thread_id=thread_id)
```


## 검증

원 리뷰 문서는 missing token 실패 뒤 같은 요청 재시도에서 deduped 처리 위험이 확인됐고, 정책 병합분은 thread-governance 정책이 실제 DM 흐름에서 적용돼 접수 카드까지 도달한 것을 라이브로 확인했다고 기록한다. 현재 코드에서는 `bindings.send_media` 호출과 `_pm_reply_recent_record` 호출의 실행 순서 자체가 "실패 시 원장 미기록"을 강제한다.

## 링크


## 갱신 이력

- 2026-07-11: 오염된 주소와 서사 제목을 지식 단위로 정리하고 이전 문서를 대체했다.
