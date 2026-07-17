# WikiGraph Fast Wheel and Lens Transition Design

## Problem

Hex View currently reaches `0.7x`, remains stationary for four additional wheel events, and then replaces the current lens root. The stationary interval makes the route change feel disconnected. Wheel zoom also needs to be 200% faster than the current `1.1` ratio per normalized wheel event.

## Approved behavior

- Interpret “200% faster” as three times the current logarithmic zoom exponent.
- Keep Hex View bounds at `0.7x` through `2.6x`.
- Preserve pointer anchoring and the finite non-strict camera margin.
- At `0.7x`, consume one additional normalized zoom-out event as the route-change intent; do not wait for five floor events.
- Preserve `{scale, x, y}` across the Hex View lens switch.
- Discard queued wheel input at the moment of route change so it cannot affect the newly mounted lens.
- Mount the incoming lens fully opaque and fade only the outgoing lens for `100ms`; do not animate scale, translation, or MiniMap geometry.
- Do not add bounce, spring, centre correction, or a map-engine dependency.

## Responsibility boundary

`tools/build-hexmap.py` owns the dependency-free camera and mount runtime. `tools/hexmap-camera.test.mjs` owns deterministic camera, speed, floor-intent, and transition-contract assertions. Generated HTML remains an output, not a second implementation source.

## Transition sequence

1. Normalize the wheel delta to one bounded event.
2. Apply a `3x` logarithmic zoom exponent.
3. If the camera newly reaches `0.7x`, render that camera without switching lenses.
4. If another positive normalized event arrives while already at `0.7x`, snapshot the camera, clear accumulated wheel state, and route to the parent Hex View lens.
5. Mount the target fully opaque at the exact snapshot, place the outgoing lens above it, and fade only the outgoing lens to transparent over `100ms`.

## Deeper-lens entry normalization

- `core/adapters -> overview` enters at `1.0x` while preserving the world coordinate at the viewport center; `0.7x` remains the route-change threshold, not the parent entry scale.
- `overview -> core/adapters` does not inherit the source `2.6x` scale.
- Deeper Hex View lenses enter at `1.0x` while preserving the world coordinate under the wheel pointer at the same local screen position.
- Clear queued wheel input before the deeper route so the target cannot immediately zoom beyond its `1.0x` entry state.

## Proof contract

- One `+120` event from `1.0x` produces the cube of the former factor: `1 / 1.1^3`.
- One `-120` event produces `1.1^3`.
- A floor route requires exactly one event after arrival at `0.7x`.
- The target lens receives the exact source camera.
- No queued delta survives the switch.
- Browser evidence must show no stationary multi-tick interval, no camera reversal, a contained MiniMap viewport, and zero console errors.
- During the transition, incoming computed opacity must remain `1`; the outgoing layer may decrease from `1` to `0`.
- A deeper Hex View browser transition must end at `1.0x`, not `2.6x`.
