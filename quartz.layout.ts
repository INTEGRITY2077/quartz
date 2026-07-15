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
