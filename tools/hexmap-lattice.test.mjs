import assert from "node:assert/strict"
import fs from "node:fs"
import test from "node:test"
import vm from "node:vm"

const htmlPath = new URL("./build-hexmap.py", import.meta.url)
const html = fs.readFileSync(htmlPath, "utf8")
const startMarker = "// HEX_LATTICE_MODEL_START"
const endMarker = "// HEX_LATTICE_MODEL_END"
const start = html.indexOf(startMarker)
const end = html.indexOf(endMarker)

assert.notEqual(start, -1, "hex lattice model start marker must exist")
assert.notEqual(end, -1, "hex lattice model end marker must exist")

const context = {}
vm.createContext(context)
vm.runInContext(
  `${html.slice(start + startMarker.length, end)}\nthis.__hexLatticeModel={HEX_RADIUS,HEX_STEP_X,HEX_STEP_Y,HEX_ORIGIN_X,HEX_ORIGIN_Y,hexCenter,latticePhaseForLens,buildTriangulatedHexLattice,cachedLatticeForLens:typeof cachedLatticeForLens==='function'?cachedLatticeForLens:null,WIKIGRAPH_LOGO_PATH};`,
  context,
)

const {
  HEX_RADIUS,
  HEX_STEP_X,
  HEX_STEP_Y,
  HEX_ORIGIN_X,
  HEX_ORIGIN_Y,
  hexCenter,
  latticePhaseForLens,
  buildTriangulatedHexLattice,
  cachedLatticeForLens,
  WIKIGRAPH_LOGO_PATH,
} = context.__hexLatticeModel

test("triangulated lattice generation is cached by authored row phase", () => {
  assert.equal(typeof cachedLatticeForLens, "function")
  const first = cachedLatticeForLens("core", 1820, 1105, 546, 331.5)
  const second = cachedLatticeForLens("core", 1820, 1105, 546, 331.5)
  const oppositePhase = cachedLatticeForLens("overview", 1820, 1105, 546, 331.5)

  assert.equal(first, second)
  assert.notEqual(first, oppositePhase)
})

test("the background and continent tiles share one 156px hex contract", () => {
  assert.equal(HEX_RADIUS, 78)
  assert.equal(HEX_STEP_X, 135.1)
  assert.equal(HEX_STEP_Y, 117)
  assert.equal(HEX_ORIGIN_X, 878.15)
  assert.equal(HEX_ORIGIN_Y, 390)
})

test("row phase matches the existing core continent node centers", () => {
  const phase = latticePhaseForLens("core")
  assert.deepEqual({ ...hexCenter(-2, -1, phase) }, { x: 607.95, y: 273 })
  assert.deepEqual({ ...hexCenter(-3, 0, phase) }, { x: 540.4, y: 390 })
  assert.deepEqual({ ...hexCenter(-2, 1, phase) }, { x: 607.95, y: 507 })
})

test("root and adapters preserve their opposite authored row phase", () => {
  for (const key of ["overview", "adapters"]) {
    const phase = latticePhaseForLens(key)
    assert.deepEqual({ ...hexCenter(0, 0, phase) }, { x: 878.15, y: 390 })
    assert.deepEqual({ ...hexCenter(-1, 1, phase) }, { x: 810.6, y: 507 })
  }
})

test("generated background contains both hex outlines and six-way triangle spokes", () => {
  const lattice = buildTriangulatedHexLattice(
    1820,
    1105,
    0,
    0,
    latticePhaseForLens("core"),
  )
  assert.ok(lattice.centers.length > 100)
  assert.match(lattice.outlinePath, /Z/)
  assert.ok(lattice.spokePath.split("M").length > lattice.centers.length * 6)
})

test("WikiGraph logo is the approved rooted hex mark", () => {
  assert.equal(
    WIKIGRAPH_LOGO_PATH,
    "M10 0L18.66 5V15L10 20L1.34 15V5ZM10 0V10M1.34 10H18.66M10 10L1.34 15M10 10L18.66 15M10 10V20",
  )
})
