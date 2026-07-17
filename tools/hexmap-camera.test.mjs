import assert from "node:assert/strict"
import fs from "node:fs"
import test from "node:test"
import vm from "node:vm"

const htmlPath = new URL("./build-hexmap.py", import.meta.url)
const html = fs.readFileSync(htmlPath, "utf8")
const startMarker = "// CAMERA_MODEL_START"
const endMarker = "// CAMERA_MODEL_END"
const start = html.indexOf(startMarker)
const end = html.indexOf(endMarker)

assert.notEqual(start, -1, "camera model start marker must exist")
assert.notEqual(end, -1, "camera model end marker must exist")

const context = {}
vm.createContext(context)
vm.runInContext(
  `${html.slice(start + startMarker.length, end)}\nthis.__cameraModel={cameraStep,wheelFactor,takeWheelDelta:typeof takeWheelDelta==='function'?takeWheelDelta:null,shouldExitFloor:typeof shouldExitFloor==='function'?shouldExitFloor:null,initialCameraForLens:typeof initialCameraForLens==='function'?initialCameraForLens:null,viewNameForLens:typeof viewNameForLens==='function'?viewNameForLens:null,scaleBoundsForLens:typeof scaleBoundsForLens==='function'?scaleBoundsForLens:null,clampScaleForLens:typeof clampScaleForLens==='function'?clampScaleForLens:null,cameraForLensSwitch:typeof cameraForLensSwitch==='function'?cameraForLensSwitch:null,transitionCamera:typeof transitionCamera==='function'?transitionCamera:null,wheelIsBlocked:typeof wheelIsBlocked==='function'?wheelIsBlocked:null,extendWheelBlock:typeof extendWheelBlock==='function'?extendWheelBlock:null,LENS_TRANSITION_MS:typeof LENS_TRANSITION_MS==='number'?LENS_TRANSITION_MS:null,WHEEL_QUIET_MS:typeof WHEEL_QUIET_MS==='number'?WHEEL_QUIET_MS:null};`,
  context,
)

const {
  cameraStep,
  wheelFactor,
  takeWheelDelta,
  shouldExitFloor,
  initialCameraForLens,
  viewNameForLens,
  scaleBoundsForLens,
  clampScaleForLens,
  cameraForLensSwitch,
  transitionCamera,
  wheelIsBlocked,
  extendWheelBlock,
  LENS_TRANSITION_MS,
  WHEEL_QUIET_MS,
} = context.__cameraModel

test("Hex View zoom-out to overview returns at 1.0x while preserving the viewport-center world anchor", () => {
  assert.equal(typeof cameraForLensSwitch, "function")
  const camera = { scale: 0.7, x: 241.25, y: 151.5 }
  const viewportCenter = { x: 1820 / 2, y: 1105 / 2 }
  const worldBefore = {
    x: (viewportCenter.x - camera.x) / camera.scale,
    y: (viewportCenter.y - camera.y) / camera.scale,
  }

  for (const switched of [cameraForLensSwitch(camera, "core", "overview")]) {
    assert.equal(switched.scale, 1)
    assert.ok(Math.abs((viewportCenter.x - switched.x) / switched.scale - worldBefore.x) < 1e-9)
    assert.ok(Math.abs((viewportCenter.y - switched.y) / switched.scale - worldBefore.y) < 1e-9)
  }
})

test("deeper Hex View enters at 1.0x while preserving the pointer world anchor", () => {
  const source = { scale: 2.6, x: -1200, y: -500 }
  const focus = { x: 900, y: 450 }
  const worldBefore = {
    x: (focus.x - source.x) / source.scale,
    y: (focus.y - source.y) / source.scale,
  }

  for (const target of ["core", "adapters"]) {
    const entered = cameraForLensSwitch(source, "overview", target, focus)
    assert.equal(entered.scale, 1)
    assert.ok(Math.abs((focus.x - entered.x) / entered.scale - worldBefore.x) < 1e-9)
    assert.ok(Math.abs((focus.y - entered.y) / entered.scale - worldBefore.y) < 1e-9)
  }
})

test("continuous camera POC has no rebound transition or wheel quiet blocker", () => {
  assert.equal(transitionCamera, null)
  assert.equal(wheelIsBlocked, null)
  assert.equal(extendWheelBlock, null)
  assert.equal(LENS_TRANSITION_MS, null)
  assert.equal(WHEEL_QUIET_MS, null)
})

test("cameraStep keeps the world point under an off-center pointer invariant", () => {
  const pointer = { x: 600, y: 400 }
  const before = { scale: 0.8, x: 182, y: 110.5 }
  const worldBefore = {
    x: (pointer.x - before.x) / before.scale,
    y: (pointer.y - before.y) / before.scale,
  }
  const after = cameraStep(
    before.scale,
    before.x,
    before.y,
    0.7,
    pointer.x,
    pointer.y,
    0.7,
  )
  const worldAfter = {
    x: (pointer.x - after.x) / after.scale,
    y: (pointer.y - after.y) / after.scale,
  }

  assert.ok(Math.abs(worldAfter.x - worldBefore.x) < 1e-9)
  assert.ok(Math.abs(worldAfter.y - worldBefore.y) < 1e-9)
})

test("Hex View uses the 0.7x to 2.6x zoom boundary only", () => {
  assert.equal(typeof scaleBoundsForLens, "function")
  assert.equal(typeof clampScaleForLens, "function")

  for (const key of ["overview", "core", "adapters"]) {
    const bounds = scaleBoundsForLens(key)
    assert.equal(bounds.min, 0.7)
    assert.equal(bounds.max, 2.6)
    assert.equal(clampScaleForLens(key, 0.1), 0.7)
    assert.equal(clampScaleForLens(key, 3.5), 2.6)
  }

  for (const key of ["board", "ledger"]) {
    const bounds = scaleBoundsForLens(key)
    assert.equal(bounds.min, 0.6)
    assert.equal(bounds.max, 4)
    assert.equal(clampScaleForLens(key, 0.1), 0.6)
    assert.equal(clampScaleForLens(key, 4.5), 4)
  }
})

test("wheelFactor normalizes direction and caps one-frame bursts", () => {
  assert.equal(wheelFactor(0), 1)
  assert.ok(Math.abs(wheelFactor(120) - 1 / 1.1 ** 3) < 1e-12)
  assert.ok(Math.abs(wheelFactor(-120) - 1.1 ** 3) < 1e-12)
  assert.equal(wheelFactor(1200), wheelFactor(120))
  assert.equal(wheelFactor(-1200), wheelFactor(-120))
})

test("Hex View exits on the first additional zoom-out event after reaching its floor", () => {
  assert.equal(typeof shouldExitFloor, "function")
  assert.equal(shouldExitFloor(0.751315, 0.7, 120), false)
  assert.equal(shouldExitFloor(0.7, 0.7, 0), false)
  assert.equal(shouldExitFloor(0.7, 0.7, -120), false)
  assert.equal(shouldExitFloor(0.7, 0.7, 120), true)
})

test("lens exit clears queued wheel input and keeps the incoming lens opaque", () => {
  assert.doesNotMatch(html, /floorIntent\s*>=\s*600/)
  assert.match(html, /wheelDelta\s*=\s*0;[\s\S]{0,240}pendingCamera=/)
  assert.match(html, /outgoingRoot\.style\.transition='opacity 100ms linear'/)
  assert.match(html, /outgoingRoot\.style\.opacity='0'/)
  assert.doesNotMatch(html, /root\.style\.opacity='0'/)
  assert.doesNotMatch(html, /root\.style\.transition='opacity 100ms linear'/)
  assert.doesNotMatch(html, /transform 100ms/)
})

test("wheel speed stays immediate while zoom uses a finite non-strict bound", () => {
  assert.equal(typeof takeWheelDelta, "function")
  assert.equal(takeWheelDelta(120), 120)
  assert.equal(takeWheelDelta(-120), -120)

  const pointer = { x: 1620, y: 200 }
  let camera = { scale: 1, x: 0, y: 0 }
  const worldPoint = {
    x: (pointer.x - camera.x) / camera.scale,
    y: (pointer.y - camera.y) / camera.scale,
  }

  while (camera.scale > 0.7) {
    const nextScale = Math.max(0.7, camera.scale * wheelFactor(takeWheelDelta(120)))
    const next = cameraStep(
      camera.scale,
      camera.x,
      camera.y,
      nextScale,
      pointer.x,
      pointer.y,
      0.7,
    )
    assert.ok(next.x >= camera.x, "zoom-out camera must not reverse at the right bound")
    camera = next
  }

  assert.ok(Math.abs((pointer.x - camera.x) / camera.scale - worldPoint.x) < 1e-9)
  assert.ok(Math.abs((pointer.y - camera.y) / camera.scale - worldPoint.y) < 1e-9)

  const extreme = cameraStep(1, 0, 0, 0.7, 5000, -5000, 0.7)
  assert.ok(extreme.x <= 0.7 * (1820 * 0.3 + 1820 * 0.12))
  assert.ok(extreme.y >= 1105 - 0.7 * (1105 + 1105 * 0.3 + 1105 * 0.12))
})

test("cameraStep approaches the full-view boundary without a floor snap", () => {
  const pointer = { x: 1475, y: 737 }
  let camera = { scale: 1, x: 0, y: 0 }
  const states = [camera]

  while (camera.scale > 0.6) {
    const nextScale = Math.max(0.6, camera.scale / 1.1)
    camera = cameraStep(camera.scale, camera.x, camera.y, nextScale, pointer.x, pointer.y)
    states.push(camera)
  }

  const beforeFloor = states.at(-2)
  const atFloor = states.at(-1)
  const repeatedFloor = cameraStep(
    atFloor.scale,
    atFloor.x,
    atFloor.y,
    0.6,
    pointer.x,
    pointer.y,
  )

  assert.equal(atFloor.scale, 0.6)
  assert.equal(repeatedFloor.scale, atFloor.scale)
  assert.ok(Math.abs(repeatedFloor.x - atFloor.x) < 1e-9)
  assert.ok(Math.abs(repeatedFloor.y - atFloor.y) < 1e-9)
  assert.ok(Math.abs(atFloor.x - beforeFloor.x) <= 20)
  assert.ok(Math.abs(atFloor.y - beforeFloor.y) <= 20)
})

test("cameraStep keeps full-view pan finite inside the non-strict margin", () => {
  const floor = cameraStep(0.620921, 339.023, 205.835, 0.6, 1475, 737)

  const minX = 1820 - 0.6 * (1820 + 1820 * 0.3 + 1820 * 0.12)
  const maxX = 0.6 * (1820 * 0.3 + 1820 * 0.12)
  const minY = 1105 - 0.6 * (1105 + 1105 * 0.3 + 1105 * 0.12)
  const maxY = 0.6 * (1105 * 0.3 + 1105 * 0.12)
  assert.ok(floor.x >= minX && floor.x <= maxX)
  assert.ok(floor.y >= minY && floor.y <= maxY)
})

test("initialCameraForLens gives Evolution View 0.8x headroom", () => {
  assert.equal(typeof initialCameraForLens, "function")
  for (const key of ["board", "ledger"]) {
    const camera = initialCameraForLens(key)
    assert.equal(camera.scale, 0.8)
    assert.ok(Math.abs(camera.x - 182) < 1e-9)
    assert.ok(Math.abs(camera.y - 110.5) < 1e-9)
  }
  for (const key of ["overview", "core", "adapters"]) {
    const camera = initialCameraForLens(key)
    assert.equal(camera.scale, 1)
    assert.equal(camera.x, 0)
    assert.equal(camera.y, 0)
  }
})

test("viewNameForLens exposes the WikiGraph 0.1.7 view names", () => {
  assert.equal(typeof viewNameForLens, "function")
  for (const key of ["overview", "core", "adapters"]) {
    assert.equal(viewNameForLens(key), "Hex View")
  }
  for (const key of ["board", "ledger"]) {
    assert.equal(viewNameForLens(key), "Evolution View")
  }
})
