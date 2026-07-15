import assert from "node:assert/strict"
import test from "node:test"

import { hexMapExplorerFilter, hexMapExplorerMap, hexMapExplorerSort } from "./explorerPolicy"

const node = (slug: string, isFolder: boolean, displayName = slug.split("/").at(-1) ?? slug) => ({
  slug,
  slugSegment: slug.split("/").at(-1) ?? slug,
  displayName,
  isFolder,
})

test("HexMap root orders Project first, core before adapters, Vocabulary last", () => {
  const roots = [node("Vocabulary", true), node("Project", true)].sort((a, b) =>
    hexMapExplorerSort(a as never, b as never),
  )
  assert.deepEqual(
    roots.map((item) => item.slugSegment),
    ["Project", "Vocabulary"],
  )

  const children = [
    node("Project/openarms/adapters", true),
    node("Project/openarms/core", true),
  ].sort((a, b) => hexMapExplorerSort(a as never, b as never))
  assert.deepEqual(
    children.map((item) => item.slugSegment),
    ["core", "adapters"],
  )
})

test("HexMap explorer hides unplaced root notes but keeps nested notes and folders", () => {
  assert.equal(hexMapExplorerFilter(node("wiki-publication-surface-sync", false) as never), false)
  assert.equal(
    hexMapExplorerFilter(
      node("Project/openarms/core/publish/wiki-publication-surface-sync", false) as never,
    ),
    true,
  )
  assert.equal(hexMapExplorerFilter(node("Project", true) as never), true)
  assert.equal(hexMapExplorerFilter(node("tags", true) as never), false)
})

test("Explorer policies survive Quartz browser serialization", () => {
  for (const policy of [hexMapExplorerFilter, hexMapExplorerMap, hexMapExplorerSort]) {
    const restored = new Function(`return ${policy.toString()}`)()
    assert.equal(typeof restored, "function")
  }
})
