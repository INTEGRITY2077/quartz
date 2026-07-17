# WikiGraph Fast Wheel and Lens Transition Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [x]`) syntax for tracking.

**Goal:** Make Hex View wheel zoom three times faster and replace the stationary `0.7x` route delay with a camera-stable `100ms` lens cross-fade.

**Architecture:** Keep the existing dependency-free camera model and expose pure helpers for the speed exponent and floor transition decision. The mount layer clears queued wheel input before routing and applies only an opacity transition to the incoming lens root.

**Tech Stack:** Python-generated dependency-free JavaScript, Node.js `node:test`, Quartz v4.5.2, in-app browser verification.

## Global Constraints

- Preserve the dirty worktree and unrelated user changes.
- Modify only the camera tests, generator, generated static viewer, and these design records.
- Keep Hex View bounds at `0.7x` through `2.6x`.
- Use a three-times logarithmic exponent and a `100ms` outgoing-only fade over an opaque incoming lens.
- Do not modify Pencil assets, Quartz layout, WikiTree content, or Evolution View bounds.
- Do not create a Git commit in this implementation slice.

---

### Task 1: Pure speed and floor-transition contracts

**Files:**
- Modify: `D:\0_PROJECT\quartz-web\tools\hexmap-camera.test.mjs`
- Modify: `D:\0_PROJECT\quartz-web\tools\build-hexmap.py`

**Interfaces:**
- Consumes: normalized wheel delta and current/floor scale.
- Produces: `wheelFactor(deltaY)` and `shouldExitFloor(scale, minScale, deltaY)`.

- [x] Add assertions that `wheelFactor(120)` equals `1 / 1.1^3`, `wheelFactor(-120)` equals `1.1^3`, and the floor exits only on a positive event received while already at the floor.
- [x] Run `node --test tools\hexmap-camera.test.mjs` and confirm the speed and floor assertions fail against the current implementation.
- [x] Add `WHEEL_ZOOM_MULTIPLIER=3` and the minimal pure floor predicate.
- [x] Run the focused test and require all camera tests to pass.

### Task 2: Route and visual transition integration

**Files:**
- Modify: `D:\0_PROJECT\quartz-web\tools\build-hexmap.py`
- Generate: `D:\0_PROJECT\quartz-web\quartz\static\hexmap.html`

**Interfaces:**
- Consumes: `shouldExitFloor(...)` and the active `{scale, x, y}` camera.
- Produces: one-event floor exit, cleared wheel accumulation, exact camera handoff, and `100ms` incoming-root opacity transition.

- [x] Add source-text assertions that the five-tick `600` threshold is absent, queued delta is cleared before route change, and the fade duration is exactly `100ms`.
- [x] Run the focused test and confirm those integration assertions fail.
- [x] Replace accumulated floor intent with the pure one-event floor decision and clear `wheelDelta` plus any pending frame before routing.
- [x] Apply an opacity-only transition to the incoming root without altering its camera transform.
- [x] Generate the static viewer and rerun the focused test.

### Task 3: Build and browser proof

**Files:**
- Verify: `D:\0_PROJECT\quartz-web\quartz\static\hexmap.html`
- Verify: `D:\0_PROJECT\quartz-web\public\static\hexmap.html`

**Interfaces:**
- Consumes: the generated viewer.
- Produces: deterministic test, Quartz build, and visible browser evidence.

- [x] Run `node --test tools\hexmap-camera.test.mjs tools\hexmap-lattice.test.mjs` and require all tests to pass.
- [x] Run the Quartz v4.5.2 build in WSL and require exit code `0`.
- [x] Reload `http://127.0.0.1:4186/static/hexmap.html#/core` and record each off-centre zoom-out state through `core -> root`.
- [x] Confirm the route changes on the first event after reaching `0.7x`, the camera does not reverse, the MiniMap viewport remains contained, and browser errors remain zero.
- [x] Leave the browser at `core / 1.0x` for user evaluation.

### Task 4: Normalize deeper Hex View entry

**Files:**
- Modify: `D:\0_PROJECT\quartz-web\tools\hexmap-camera.test.mjs`
- Modify: `D:\0_PROJECT\quartz-web\tools\build-hexmap.py`
- Generate: `D:\0_PROJECT\quartz-web\quartz\static\hexmap.html`

**Interfaces:**
- Consumes: source camera, source/target lens keys, and the local pointer focus.
- Produces: viewport-center-anchored `1.0x` parent return and pointer-anchored `1.0x` deeper entry; `0.7x` remains the Hex View exit threshold.

- [x] Add a failing test proving `overview -> core/adapters` must enter at `1.0x` while preserving the pointer world coordinate.
- [x] Confirm the current exact-camera handoff fails with `2.6 !== 1.0`.
- [x] Rebase only deeper Hex View handoffs and clear queued wheel input before routing.
- [x] Regenerate, build, and verify the real browser transition ends at `core / 1.0x`.

### Task 5: Remove transition background exposure

**Files:**
- Modify: `D:\0_PROJECT\quartz-web\tools\hexmap-camera.test.mjs`
- Modify: `D:\0_PROJECT\quartz-web\tools\build-hexmap.py`
- Generate: `D:\0_PROJECT\quartz-web\quartz\static\hexmap.html`

**Interfaces:**
- Consumes: the incoming and outgoing mounted lens roots.
- Produces: an incoming root fixed at opacity `1` and an outgoing root fading from `1` to `0` over `100ms`.

- [x] Add a failing source-contract test rejecting incoming opacity and incoming opacity transitions.
- [x] Confirm the current two-sided dissolve fails the test.
- [x] Remove incoming opacity mutation and retain only the outgoing fade.
- [x] Regenerate, build, and verify computed incoming opacity remains `1` throughout a real transition.
