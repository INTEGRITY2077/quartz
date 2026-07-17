# WikiGraph Continuous Camera POC Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Prove that Hex View can cross the `0.7x` lens boundary without resetting scale, camera center, or the world point under the wheel pointer.

**Architecture:** Keep one camera snapshot in the framework-neutral static viewer and hand it from the outgoing Hex View lens to the incoming Hex View lens. A lens route replaces the rendered layer, but it must not create a new camera target or animate back to `1.0x`. Zoom math remains pointer-anchored until finite pan bounds clamp the result.

**Tech Stack:** dependency-free JavaScript embedded by Python, Node.js `node:test`, Quartz v4.5.2 static generation.

## Global Constraints

- Preserve the existing dirty worktree and unrelated edits.
- Limit continuous handoff to `overview`, `core`, and `adapters` in this POC.
- Keep Hex View bounds at `0.7x` through `2.6x`.
- Do not change Evolution View entry scale or its `0.6x` lower bound.
- Do not add Mercator projection, geographic tiles, or a map-engine dependency.

---

### Task 1: Continuous Hex View camera contract

**Files:**
- Modify: `D:\0_PROJECT\quartz-web\tools\hexmap-camera.test.mjs`
- Modify: `D:\0_PROJECT\quartz-web\tools\build-hexmap.py`

**Interfaces:**
- Consumes: `{scale, x, y}` camera snapshots and source/target lens keys.
- Produces: `cameraForLensSwitch(camera, sourceLens, targetLens)` and pointer-anchored `cameraStep(...)` results.

- [x] Write tests requiring exact camera preservation for Hex-to-Hex switches.
- [x] Run the camera test and verify it fails because the handoff function is missing and the old center blend moves the pointer world coordinate.
- [x] Add the smallest camera handoff function and remove floor-centering from the pointer zoom equation.
- [x] Run the focused tests and verify they pass.

### Task 2: Route integration without rebound

**Files:**
- Modify: `D:\0_PROJECT\quartz-web\tools\build-hexmap.py`
- Generate: `D:\0_PROJECT\quartz-web\quartz\static\hexmap.html`
- Sync: `D:\0_PROJECT\quartz-web\public\static\hexmap.html`

**Interfaces:**
- Consumes: the current camera at the moment a Hex View route changes.
- Produces: the same camera on the newly mounted lens, with no transition frame and no wheel quiet-period blocker.

- [x] Replace `pendingEntryScale` with a full pending camera handoff.
- [x] Remove the `0.7x -> 1.0x` transition path from Hex View route changes.
- [x] Keep direct URL entry behavior unchanged.
- [x] Generate the static HTML and synchronize the served copy.

### Task 3: Proof gates

**Files:**
- Test: `D:\0_PROJECT\quartz-web\tools\hexmap-camera.test.mjs`
- Test: `D:\0_PROJECT\quartz-web\tools\hexmap-lattice.test.mjs`

**Interfaces:**
- Consumes: generated viewer output.
- Produces: automated and visible evidence for the POC verdict.

- [x] Run both Node test suites.
- [x] Run the Quartz build.
- [x] In the browser, cross `core -> overview -> core` and record scale and transform before/after.
- [x] Confirm no camera error and no scale rebound above `0.7x` during the switch. The only browser warning is the pre-existing Tailwind CDN development warning.

### Task 4: Zoom-boundary input integration

> **Superseded:** The `20`-unit frame split reduced the visible snap but made wheel navigation unacceptably slow. It is retained below only as experiment history and is not the current camera contract.

**Files:**
- Modify: `D:\0_PROJECT\quartz-web\tools\hexmap-camera.test.mjs`
- Modify: `D:\0_PROJECT\quartz-web\tools\build-hexmap.py`

**Interfaces:**
- Consumes: accumulated wheel delta.
- Produces: `takeWheelDelta(deltaY)` with a maximum absolute value of `20` per animation frame.

- [x] Reproduce the off-center `0.7x` hard-bound collision in the browser.
- [x] Add a failing test for maximum frame travel and reverse correction at the boundary.
- [x] Split wheel accumulation into `20`-unit animation-frame increments without adding rebound easing.
- [x] Regenerate the viewer, run Quartz, and verify the updated browser behavior.

### Task 5: Immediate wheel input with a finite non-strict boundary

**Files:**
- Modify: `D:\0_PROJECT\quartz-web\tools\hexmap-camera.test.mjs`
- Modify: `D:\0_PROJECT\quartz-web\tools\build-hexmap.py`
- Generate: `D:\0_PROJECT\quartz-web\quartz\static\hexmap.html`
- Build: `D:\0_PROJECT\quartz-web\public\static\hexmap.html`

**Interfaces:**
- Consumes: the complete wheel delta for the current frame and the pointer-anchored camera target.
- Produces: immediate `120`-unit wheel handling inside a finite camera region extended by a `12%` interaction margin.

- [x] Replace the slow-integration test with a contract requiring immediate wheel input and monotonic off-centre zoom-out.
- [x] Verify the new test fails against the `20`-unit implementation.
- [x] Restore immediate wheel processing and apply the extra finite margin to wheel and drag bounds.
- [x] Keep hard clamping out of the render path so the pointer anchor is not corrected a second time.
- [x] Regenerate the viewer, pass the camera and lattice suites, and complete a Quartz v4.5.2 build.
- [x] Verify the off-centre zoom-out and MiniMap viewport in the browser. At the `0.7x` floor, the off-centre X trace remained monotonic (`0 -> 147 -> 281 -> 403 -> 486`) and the rendered viewport stayed inside the MiniMap with zero browser errors.
