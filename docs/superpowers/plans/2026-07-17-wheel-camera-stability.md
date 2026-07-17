# Wheel Camera Stability Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 빠른 휠 축소와 전체 보기 경계에서 카메라가 불연속적으로 재보정되는 현상을 제거한다.

**Architecture:** 단일 HTML 안에 테스트 가능한 순수 카메라 계산 함수를 두고, 휠 이벤트는 한 프레임 단위로 합산한다. 렌더링과 렌즈 전환은 기존 경계를 유지하되 최소 배율의 별도 중앙 스냅과 이벤트 개수 의존을 제거한다.

**Tech Stack:** 정적 HTML, 브라우저 DOM API, Node.js 내장 test/vm

## Global Constraints

- 수정 원본은 `D:\0_PROJECT\quartz-web\quartz\static\hexmap.html`이다.
- `D:\0_PROJECT\quartz-web\public\static\hexmap.html`은 검증용 제공본으로 원본과 동일하게 동기화한다.
- Pencil 파일, Quartz 레이아웃, 노드 데이터, MiniMap 박스 크기는 변경하지 않는다.
- 현재 사용자의 미추적·수정 파일을 정리하거나 덮어쓰지 않는다.

---

### Task 1: Camera wheel stability

**Files:**
- Create: `D:\0_PROJECT\quartz-web\tools\hexmap-camera.test.mjs`
- Modify: `D:\0_PROJECT\quartz-web\quartz\static\hexmap.html`
- Sync: `D:\0_PROJECT\quartz-web\public\static\hexmap.html`

**Interfaces:**
- Consumes: 현재 `iScale`, `ix`, `iy`, 포인터의 필드 좌표 `lx`, `ly`, 휠 `deltaY`.
- Produces: `cameraStep(scale, x, y, nextScale, pointerX, pointerY)`와 `wheelFactor(deltaY)`.

- [x] 순수 카메라 모델이 없는 상태에서 실패하는 회귀 테스트를 작성한다.
- [x] `node --test tools/hexmap-camera.test.mjs`가 카메라 모델 부재로 실패하는지 확인한다.
- [x] 포인터→중심 보간, 경계 클램프, 휠 정규화, 프레임 합산을 최소 구현한다.
- [x] 회귀 테스트와 인라인 스크립트 구문 검사를 통과시킨다.
- [x] 제공본을 동기화하고 `#/`, `#/core`에서 실제 휠·MiniMap·콘솔을 검증한다.

## Self-review

- 설계 요구는 단일 Task에 모두 대응한다.
- 플레이스홀더와 별도 의존성은 없다.
- 함수명과 테스트 대상은 일치한다.

### Task 2: Evolution View entry scale

**Files:**
- Modify: `D:\0_PROJECT\quartz-web\tools\hexmap-camera.test.mjs`
- Modify: `D:\0_PROJECT\quartz-web\quartz\static\hexmap.html`
- Sync: `D:\0_PROJECT\quartz-web\public\static\hexmap.html`

**Interfaces:**
- Consumes: 렌즈 키 `overview | core | adapters | board | ledger`.
- Produces: `initialCameraForLens(key)`와 마운트 시 휠 버퍼 초기화.

- [x] `board/ledger=0.8x`, 나머지 렌즈=`1.0x`를 요구하는 실패 테스트를 작성한다.
- [x] 테스트가 초기 카메라 함수 부재로 실패하는지 확인한다.
- [x] Evolution View 초기 중앙 카메라와 마운트 시 잔여 휠 취소를 구현한다.
- [x] 직접 URL과 휠 기반 진입 모두 `0.8x`인지 브라우저에서 확인한다.

### Task 3: WikiGraph 0.1.7 naming

**Files:**
- Modify: `D:\0_PROJECT\quartz-web\tools\hexmap-camera.test.mjs`
- Modify: `D:\0_PROJECT\quartz-web\quartz\static\hexmap.html`
- Sync: `D:\0_PROJECT\quartz-web\public\static\hexmap.html`

**Interfaces:**
- Consumes: 렌즈 키 `overview | core | adapters | board | ledger`.
- Produces: `viewNameForLens(key)`와 `WikiGraph / Hex View / Evolution View` 사용자 표면.

- [x] 뷰별 0.1.7 명칭을 요구하는 실패 테스트를 작성한다.
- [x] 테스트가 명칭 함수 부재로 실패하는지 확인한다.
- [x] 헤더·layout 통계·문서 제목에 동적 명칭을 적용한다.
- [x] Hex View와 Evolution View를 실제 브라우저에서 확인한다.
