import { h } from "preact"
import { PageLayout, SharedLayout } from "./quartz/cfg"
import { QuartzComponent } from "./quartz/components/types"
import * as Component from "./quartz/components"
import {
  hexMapExplorerFilter,
  hexMapExplorerMap,
  hexMapExplorerSort,
} from "./quartz/util/explorerPolicy"

const explorerOptions = {
  sortFn: hexMapExplorerSort,
  mapFn: hexMapExplorerMap,
  filterFn: hexMapExplorerFilter,
}

const GlossaryBottomSection: QuartzComponent = () =>
  h("section", { class: "glossary-bottom-section" }, [
    h("h2", {}, "Vocabulary"),
    h("p", {}, [
      "이 페이지에서 쓰인 조어는 ",
      h("a", { href: "/Vocabulary" }, "Vocabulary"),
      "에서 정의·권위출처·우리용법·별칭을 확인할 수 있습니다.",
    ]),
  ])

// 지식 단위 좌표: frontmatter의 node_id·revision·status를 제목 아래에 노출한다
const NodeIdBadge: QuartzComponent = ((props: any) => {
  const fm = props.fileData?.frontmatter
  if (!fm?.node_id && !fm?.superseded_by) return null
  const bits: string[] = []
  if (fm.node_id) bits.push(String(fm.node_id), `r${fm.revision ?? 1}`)
  if (fm.status) bits.push(String(fm.status))
  const children: any[] = [
    h(
      "p",
      {
        class: "node-id-badge",
        style: "font-family: var(--codeFont); font-size: 0.75rem; color: var(--gray); margin: 0 0 0.5rem 0;",
      },
      bits.join(" · "),
    ),
  ]
  // 계보 배너: superseded 노트는 정본이 아님을 명시하고 후계로 안내한다
  const succ = fm.superseded_by ? String(fm.superseded_by).replace(/^\[\[|\]\]$/g, "") : null
  if (succ) {
    children.push(
      h(
        "p",
        {
          class: "superseded-banner",
          style:
            "font-size: 0.85rem; color: #a15c5c; border: 1px solid #a15c5c55; border-radius: 6px; padding: 0.4rem 0.7rem; margin: 0 0 0.75rem 0;",
        },
        [
          "이 판은 대체되었습니다(superseded) — 현재 정본: ",
          h("a", { href: "/" + succ.split("|")[0] }, succ.split("|")[0].split("/").pop()),
        ],
      ),
    )
  }
  return h("div", {}, children)
}) as QuartzComponent

// components shared across all pages
export const sharedPageComponents: SharedLayout = {
  head: Component.Head(),
  header: [],
  afterBody: [GlossaryBottomSection],
  footer: Component.Footer({
    links: {},
  }),
}

// components for pages that display a single page (e.g. a single note)
export const defaultContentPageLayout: PageLayout = {
  beforeBody: [
    Component.ConditionalRender({
      component: Component.Breadcrumbs(),
      condition: (page) => page.fileData.slug !== "index",
    }),
    Component.ArticleTitle(),
    NodeIdBadge,
    Component.ContentMeta(),
    Component.TagList(),
  ],
  left: [
    Component.PageTitle(),
    Component.MobileOnly(Component.Spacer()),
    Component.Flex({
      components: [
        {
          Component: Component.Search(),
          grow: true,
        },
        { Component: Component.Darkmode() },
        { Component: Component.ReaderMode() },
      ],
    }),
    Component.Explorer(explorerOptions),
  ],
  right: [
    Component.Graph({
      localGraph: { showTags: true, removeTags: ["promoted-decision"] },
      globalGraph: { showTags: true, removeTags: ["promoted-decision"] },
    }),
    Component.DesktopOnly(Component.TableOfContents()),
    Component.Backlinks(),
  ],
}

// components for pages that display lists of pages  (e.g. tags or folders)
export const defaultListPageLayout: PageLayout = {
  beforeBody: [Component.Breadcrumbs(), Component.ArticleTitle(), Component.ContentMeta()],
  left: [
    Component.PageTitle(),
    Component.MobileOnly(Component.Spacer()),
    Component.Flex({
      components: [
        {
          Component: Component.Search(),
          grow: true,
        },
        { Component: Component.Darkmode() },
      ],
    }),
    Component.Explorer(explorerOptions),
  ],
  right: [],
}
