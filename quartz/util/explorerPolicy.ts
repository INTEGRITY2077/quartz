type ExplorerPolicyNode = {
  slug: string
  slugSegment: string
  displayName: string
  isFolder: boolean
}

export const hexMapExplorerSort = (a: ExplorerPolicyNode, b: ExplorerPolicyNode) => {
  const priority: Record<string, number> = {
    Project: 0,
    core: 0,
    adapters: 1,
    Vocabulary: 999,
  }
  const aPriority = a.isFolder ? (priority[a.slugSegment] ?? 100) : 100
  const bPriority = b.isFolder ? (priority[b.slugSegment] ?? 100) : 100
  if (aPriority !== bPriority) return aPriority - bPriority
  if (!a.isFolder && b.isFolder) return 1
  if (a.isFolder && !b.isFolder) return -1
  return a.displayName.localeCompare(b.displayName, "ko", {
    numeric: true,
    sensitivity: "base",
  })
}

export const hexMapExplorerMap = (node: ExplorerPolicyNode) => {
  return node
}

export const hexMapExplorerFilter = (node: ExplorerPolicyNode) => {
  if (node.slugSegment === "tags") return false
  if (!node.isFolder && !String(node.slug).includes("/")) return false
  return true
}
