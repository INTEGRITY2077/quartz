# Wheel Camera Stability Design

## Goal

`D:\0_PROJECT\quartz-web\quartz\static\hexmap.html`에서 빠른 휠 축소 시 포인터 중심 카메라, 축소 경계, 최소 배율 중앙 보정이 충돌해 발생하는 덜컹임을 제거한다.

## Approved interaction contract

- 지형이 화면보다 큰 배율에서는 포인터 아래 세계 좌표를 유지한다.
- `1.0x` 아래에서는 포인터 기준점에서 지도 중심으로 `smoothstep` 보간한다.
- `0.6x` 진입 시 별도의 강제 중앙 스냅을 실행하지 않는다.
- 같은 프레임에 들어온 휠 입력은 합산하고 한 번만 카메라에 반영한다.
- 상위 렌즈 전환은 휠 이벤트 개수가 아니라 정규화된 추가 축소량으로 판정한다.
- MiniMap의 현재 내부 경계 계산과 렌즈·노드·지형 데이터는 변경하지 않는다.
- Evolution View인 `board`와 `ledger`는 `0.8x` 중앙 정렬로 진입한다.
- `overview`, `core`, `adapters`는 기존 `1.0x` 진입을 유지한다.
- 렌즈 마운트 시 이전 뷰에서 남은 휠 델타와 예약 프레임을 취소한다.

## Alternatives considered

1. `1.0x` 아래에서 즉시 중앙 고정: 단순하지만 첫 경계 진입에서 새 점프가 생긴다.
2. 포인터→중심 보간과 프레임 합산: 기존 포인터 확대를 보존하면서 경계 진입을 연속적으로 만든다. 이 방식을 채택한다.
3. 관성 카메라 엔진 도입: 가장 부드럽지만 현재 단일 HTML 목업에 과도한 상태와 튜닝 변수를 추가하므로 보류한다.

## Verification

- 순수 카메라 모델의 최소 배율 반복 안정성과 휠 정규화 테스트.
- `#/`와 `#/core`에서 실제 휠 입력으로 카메라 변환 연속성 측정.
- MiniMap 포커스가 모든 배율에서 내부 경계를 벗어나지 않는지 확인.
- 스크립트 구문, HTTP 200, 브라우저 콘솔 오류를 확인한다.

## WikiGraph 0.1.7 naming contract

- 사용자 노출 제품명은 `WikiGraph`다.
- `overview`, `core`, `adapters`의 뷰 이름은 `Hex View`다.
- `board`, `ledger`의 뷰 이름은 `Evolution View`다.
- 헤더와 `layout` 통계에 같은 뷰 이름을 사용하고 문서 제목도 동기화한다.
- `HexMap 0.1.6` 프레임 ID, 라우트 키, 데이터 스키마는 호환성을 위해 변경하지 않는다.
