#!/usr/bin/env python3
"""build-hexmap.py — content/ 위키노트에서 HexMap 정적 페이지를 파생한다.

HexMap 0.1.6 기본 프레임(hexmap-map.pen)의 소비층 구현 — 목업 실측 좌표 준수:
- 대륙 = Project/openarms의 core·adapters (Vocabulary는 지도에 올리지 않는다 — 유저 결정 2026-07-16)
- 타일 = 모듈(폴더), 목업의 폴리곤 좌표·팔레트·점·라벨 문법 그대로
- 좌측 rail-card(tree·wiki search·dataset·stats), minimap, zoom, zbadge, footer = 0.1.6 크롬
- 교차 엣지 = 노트 [[링크]]의 core↔adapters 집계 (edge_status·weight 미연결 문법)
- 파생값은 content/ 스캔으로만 계산한다 (손기입 금지)

출력: quartz/static/hexmap.html (자급자족 단일 파일)
"""
from __future__ import annotations

import datetime
import math
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
CONTENT = HERE / "content"
OUT = HERE / "quartz" / "static" / "hexmap.html"

# ── 0.1.6 실측값 (hexmap-map.pen VARHW/hex-field) ──────────────────────────
PAPER, INK, SEA, HAIR = "#FBFAF7", "#26221A", "#C3D3DC", "#E7E1D4"
CARD_STROKE = "#E2DCCF"
TILE = 156  # polygon bounding box
PALETTE = {
    "board": "#D9C87E", "condense": "#A5764F", "decision": "#C6B39A",
    "memory": "#AFC29B", "cli": "#655E54", "gates": "#8E86AB",
    "runtime": "#8A5F55", "publish": "#EAD9DB", "transport": "#5F8D7E",
    "seat": "#B98AA3", "seats": "#8B6F76", "telegram": "#9A6B52",
}
FALLBACK = ["#B9A88C", "#93A68E", "#A08CA6", "#8CA0A6", "#A6968C"]
# 목업 타일 좌상단 (x, y) — hex-field 좌표계 1820x1105
MOCK_XY = {
    "board": (800.15, 312), "condense": (935.25, 312), "gates": (1070.35, 312),
    "runtime": (1205.45, 312), "memory": (732.6, 429), "decision": (867.7, 429),
    "publish": (1002.8, 429), "transport": (1137.9, 429), "seat": (1273, 429),
    "cli": (935.25, 546), "seats": (1137.9, 663), "telegram": (1273, 663),
}
PILLS = {"core": (1047.52, 275.24, 66.56), "adapters": (1231.45, 626.24, 104)}


def luminance(hexcolor: str) -> float:
    h = hexcolor.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return 0.299 * r + 0.587 * g + 0.114 * b


def flat_hex_points(x: float, y: float, s: float) -> str:
    """목업 폴리곤: bounding box (x,y,s,s)의 flat-top 육각형."""
    cx, cy, r = x + s / 2, y + s / 2, s / 2
    pts = []
    for i in range(6):
        a = math.radians(60 * i)
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return " ".join(pts)


def scan():
    def modules_of(base: Path, url_prefix: str):
        mods = []
        for d in sorted(p for p in base.iterdir() if p.is_dir()):
            count = len(list(d.rglob("*.md")))
            if count:
                mods.append((d.name, count, f"{url_prefix}/{d.name}/"))
        return mods

    comms = {}
    core = CONTENT / "Project" / "openarms" / "core"
    if core.exists():
        comms["core"] = modules_of(core, "/Project/openarms/core")
    adapters = CONTENT / "Project" / "openarms" / "adapters"
    if adapters.exists():
        comms["adapters"] = modules_of(adapters, "/Project/openarms/adapters")

    def locate(rel: str):
        parts = rel.split("/")
        if parts[0] == "Project" and len(parts) > 3 and parts[2] in ("core", "adapters"):
            return (parts[2], parts[3])
        return None

    link_re = re.compile(r"\[\[([^\]|#]+)")
    agg = Counter()
    total_notes = 0
    for md in CONTENT.rglob("*.md"):
        total_notes += 1
        rel = md.relative_to(CONTENT).as_posix()
        src = locate(rel)
        if not src:
            continue
        for m in link_re.finditer(md.read_text(encoding="utf-8")):
            dst = locate(m.group(1).strip().rstrip("/"))
            if dst and dst != src and dst[0] != src[0]:
                agg[(src, dst)] += 1
    return comms, agg, total_notes


def build():
    comms, agg, total_notes = scan()
    svg = []

    # 배경 육각 셀 아웃라인 (목업 background:hex-cell-outlines의 문법)
    bg = []
    s3 = math.sqrt(3)
    step_x, step_y, br = 78 * 1.5, 78 * s3, 78
    row = 0
    y = -br
    while y < 1105 + br:
        x = -br + (step_x if row % 2 else 0)
        while x < 1820 + br:
            bg.append(f"M{x + br:.0f} {y:.0f}")
            for i in range(1, 7):
                a = math.radians(60 * i)
                bg.append(f"L{x + br * math.cos(a):.0f} {y + br * math.sin(a):.0f}")
            x += step_x * 2
        row += 1
        y += step_y / 2
    svg.append(f'<path d="{" ".join(bg)}" fill="none" stroke="#6E879329" stroke-width="0.8"/>')

    # 타일 (목업 좌표 우선, 미지 모듈은 코어 아래 이어붙임)
    tiles = {}
    extra_x = {"core": 800.15, "adapters": 1408.1}
    for comm, mods in comms.items():
        for mod, count, url in mods:
            if mod in MOCK_XY:
                x, y = MOCK_XY[mod]
            else:
                x = extra_x[comm]
                y = 780 if comm == "core" else 663
                extra_x[comm] += 135.1
            cx, cy = x + TILE / 2, y + TILE / 2
            tiles[(comm, mod)] = (cx, cy)
            fill = PALETTE.get(mod, FALLBACK[hash(mod) % len(FALLBACK)])
            txt = PAPER if luminance(fill) < 140 else INK
            dot_fill = "#FBFAF7DD" if txt == PAPER else "#26221A99"
            svg.append(
                f'<a href="{url}"><g class="tile">'
                f'<polygon points="{flat_hex_points(x, y, TILE)}" fill="{fill}" stroke="#26221A33" stroke-width="1.1"/>'
                f'<circle cx="{cx:.1f}" cy="{y + 62:.1f}" r="4.55" fill="{dot_fill}"/>'
                f'<text x="{cx:.1f}" y="{y + 98:.1f}" text-anchor="middle" fill="{txt}" '
                f'font-size="18.5" font-weight="700" font-family="JetBrains Mono,monospace">{mod}</text>'
                f"</g></a>"
            )

    # 교차 엣지 core↔adapters (목업 문법: 잉크색 선 + 흰 알약 칩)
    edges = agg.most_common(3)
    for (src, dst), n in edges:
        if src not in tiles or dst not in tiles:
            continue
        x1, y1 = tiles[src]
        x2, y2 = tiles[dst]
        d = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / d, (y2 - y1) / d
        x1e, y1e, x2e, y2e = x1 + ux * 62, y1 + uy * 62, x2 - ux * 62, y2 - uy * 62
        w = 1.8 + 1.5 * (n / edges[0][1])
        svg.insert(1, f'<line x1="{x1e:.0f}" y1="{y1e:.0f}" x2="{x2e:.0f}" y2="{y2e:.0f}" '
                      f'stroke="#26221A99" stroke-width="{w:.1f}" stroke-linecap="round"/>')
        mx, my = (x1e + x2e) / 2, (y1e + y2e) / 2
        svg.append(f'<g><rect x="{mx - 40:.0f}" y="{my - 11:.0f}" rx="10" width="80" height="21" '
                   f'fill="#FFFFFF" stroke="#26221A33"/>'
                   f'<text x="{mx:.0f}" y="{my + 4:.0f}" text-anchor="middle" fill="{INK}" '
                   f'font-size="10" font-family="Roboto Mono,monospace">links · {n}</text></g>')

    # 대륙 알약 (목업 좌표)
    for comm, (px, py, pw) in PILLS.items():
        if comm not in comms:
            continue
        svg.append(f'<g><rect x="{px:.1f}" y="{py:.1f}" rx="19.76" width="{pw}" height="39.52" '
                   f'fill="#FFFFFF80" stroke="{INK}" stroke-width="3"/>'
                   f'<text x="{px + pw / 2:.1f}" y="{py + 26:.1f}" text-anchor="middle" fill="{INK}" '
                   f'font-size="15" font-weight="700" font-family="JetBrains Mono,monospace">{comm}</text></g>')

    # ── rail-card: tree / wiki search / dataset / stats ────────────────────
    tree_rows = ['<div class="tr b">▾ Project</div>', '<div class="tr b" style="padding-left:10px">▾ openarms</div>',
                 '<div class="tr accent" style="padding-left:20px">▾ core</div>']
    for mod, count, url in comms.get("core", []):
        tree_rows.append(f'<a class="tr leaf" style="padding-left:34px" href="{url}">▪ {mod}</a>')
    tree_rows.append('<div class="tr" style="padding-left:20px">▸ adapters</div>')
    tree_rows.append('<a class="tr b" href="/Vocabulary/">▸ Vocabulary</a>')
    n_modules = sum(len(m) for m in comms.values())
    n_xlinks = sum(agg.values())
    stats_rows = "".join(
        f'<div class="st"><span>{k}</span><span>{v}</span></div>'
        for k, v in [("notes", total_notes), ("modules", n_modules), ("cross links", n_xlinks)])

    latest = max(p.stat().st_mtime for p in CONTENT.rglob("*.md"))
    generated = datetime.datetime.fromtimestamp(latest).strftime("%Y-%m-%d %H:%M")

    html = f"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>HexMap — openarms</title>
<style>
  * {{ margin:0; box-sizing:border-box; }}
  body {{ background:{PAPER}; color:{INK}; font-family:'Noto Sans KR',sans-serif; height:100vh; display:flex; flex-direction:column; }}
  header, footer {{ background:{PAPER}; padding:0 26px; height:56px; flex:0 0 56px; display:flex; align-items:center; justify-content:space-between; }}
  header {{ border-bottom:1px solid {HAIR}; }} footer {{ border-top:1px solid {HAIR}; font-size:12.5px; color:#8A8578; }}
  .brand {{ font-weight:700; font-size:17px; }} .brand a {{ color:{INK}; text-decoration:none; }}
  .pathbar {{ background:#FFF; border:1px solid #D8D2C4; border-radius:4px; height:40px; width:640px; display:flex; align-items:center; padding:0 14px; font-family:'Roboto Mono',monospace; font-size:13.5px; color:#55504E; }}
  #sea {{ flex:1; background:{SEA}; overflow:hidden; position:relative; }}
  svg#map {{ width:100%; height:100%; cursor:grab; }} svg#map:active {{ cursor:grabbing; }}
  .tile:hover polygon {{ stroke:{INK}; stroke-width:2.6; }}
  #rail {{ position:absolute; left:16px; top:16px; width:320px; background:#FFF; border:1px solid {CARD_STROKE}; border-radius:8px; padding:21px; display:flex; flex-direction:column; gap:16px; }}
  .rh {{ font-family:'Roboto Mono',monospace; font-size:13px; letter-spacing:.7px; color:#8A8578; margin-bottom:5px; }}
  .tr {{ display:block; font-size:13.5px; color:#55504E; line-height:1.65; text-decoration:none; }}
  .tr.b {{ color:{INK}; font-weight:600; }} .tr.accent {{ color:#7A3B2E; font-weight:600; }}
  .tr.leaf:hover {{ color:{INK}; text-decoration:underline; }}
  .box {{ background:#FFF; border:1px solid #D8D2C4; border-radius:4px; padding:9px 12px; font-size:14px; color:#55504E; display:flex; justify-content:space-between; align-items:center; }}
  .box.ph {{ color:#A8A090; }}
  .btn {{ background:#EFEAE0; border-radius:4px; padding:10px 0; text-align:center; font-weight:600; font-size:14px; color:#55504E; text-decoration:none; display:block; }}
  .st {{ display:flex; justify-content:space-between; font-size:13px; color:#55504E; line-height:1.8; }}
  .st span:last-child {{ font-family:'Roboto Mono',monospace; color:{INK}; }}
  #legend {{ position:absolute; left:352px; bottom:16px; background:#FFF; border:1px solid {CARD_STROKE}; border-radius:8px; padding:13px 15px; max-width:352px; }}
  #legend h2 {{ font-family:'Roboto Mono',monospace; font-size:11px; letter-spacing:.8px; color:#8A8578; margin-bottom:8px; }}
  .chip {{ display:inline-block; margin:0 5px 6px 0; padding:2px 9px; border:1px solid #1783FF; border-radius:10px; background:#EAF3FF; color:#1783FF; font-family:'Roboto Mono',monospace; font-size:10.5px; font-weight:700; text-decoration:none; }}
  .chip:hover {{ background:#1783FF; color:#fff; }}
  #legend p {{ font-size:11px; color:#A15C5C; margin-top:4px; font-family:'Roboto Mono',monospace; }}
  #zoomers {{ position:absolute; right:22px; top:20px; display:flex; flex-direction:column; gap:8px; }}
  #zoomers button {{ width:44px; height:36px; background:#FFF; border:1px solid {CARD_STROKE}; border-radius:8px; font-size:17px; color:#55504E; cursor:pointer; }}
  #zbadge {{ position:absolute; right:12px; top:50%; background:#fff; border:1px solid {CARD_STROKE}; border-radius:18px; padding:7px 15px; font-family:'Roboto Mono',monospace; font-size:13px; color:#55504E; }}
  #minimap {{ position:absolute; right:16px; bottom:16px; width:234px; height:162px; background:#C7D7E3CC; border:1px solid #DED6C8; border-radius:6px; overflow:hidden; }}
</style></head><body>
<header><div class="brand"><a href="/">openarms</a></div><div class="pathbar">openarms&nbsp;/&nbsp;HexMap</div><div style="width:120px"></div></header>
<div id="sea">
  <svg id="map" viewBox="0 0 1820 1105" xmlns="http://www.w3.org/2000/svg">{''.join(svg)}</svg>
  <div id="rail">
    <div><div class="rh">tree</div>{''.join(tree_rows)}</div>
    <div><div class="rh">wiki search</div>
      <div class="box ph">search: module / doc…</div>
      <a class="btn" href="/" style="margin-top:8px">search</a></div>
    <div><div class="rh">dataset</div><div class="box"><span>openarms</span><span>▾</span></div></div>
    <div><div class="rh">stats</div>{stats_rows}</div>
  </div>
  <div id="zoomers"><button id="zin">+</button><button id="zout">−</button><button id="zfit" title="fit">⛶</button></div>
  <div id="zbadge">1.0x</div>
  <div id="legend">
    <h2>TYPED EDGES · VOCABULARY</h2>
    <div><a class="chip" href="/Vocabulary/graph/supersede">supersede</a><a class="chip" href="/Vocabulary/graph/supports">supports</a><a class="chip" href="/Vocabulary/graph/refutes">refutes</a><a class="chip" href="/Vocabulary/graph/contains">contains</a><a class="chip" href="/Vocabulary/graph/observed">observed</a><a class="chip" href="/Vocabulary/graph/inferred">inferred</a><a class="chip" href="/Vocabulary/graph/ambiguous">ambiguous</a><a class="chip" href="/Vocabulary/graph/edge-weight">edge-weight</a><a class="chip" href="/Vocabulary/graph/pending">pending</a><a class="chip" href="/Vocabulary/graph/current">current</a></div>
    <p>edge_status · edge_weight 미연결 — published snapshot 계약 착지 전.<br>현재 선은 노트 링크 집계의 투영이다.</p>
  </div>
  <svg id="minimap" viewBox="0 0 1820 1105" preserveAspectRatio="xMidYMid meet"><rect width="1820" height="1105" fill="#C7D7E3"/>{''.join(s for s in svg if s.startswith('<a href'))}<rect id="mmview" x="0" y="0" width="1820" height="1105" fill="none" stroke="#26221A" stroke-width="14"/></svg>
</div>
<footer><span>HexMap 0.1.6 문법 · 소비 표면 — 정본은 위키노트에 있다</span><span>content sync {generated}</span></footer>
<script>
  const svgEl = document.getElementById('map'), badge = document.getElementById('zbadge'), mmv = document.getElementById('mmview');
  let vb = [0, 0, 1820, 1105], drag = null;
  const apply = () => {{
    svgEl.setAttribute('viewBox', vb.join(' '));
    badge.textContent = (1820 / vb[2]).toFixed(1) + 'x';
    mmv.setAttribute('x', vb[0]); mmv.setAttribute('y', vb[1]);
    mmv.setAttribute('width', vb[2]); mmv.setAttribute('height', vb[3]);
  }};
  const zoom = (k, ox, oy) => {{
    const nw = Math.min(3600, Math.max(450, vb[2] * k));
    const mx = vb[0] + ox * vb[2], my = vb[1] + oy * vb[3];
    vb = [mx - ox * nw, my - oy * nw * 1105 / 1820, nw, nw * 1105 / 1820];
    apply();
  }};
  svgEl.addEventListener('wheel', e => {{ e.preventDefault(); zoom(e.deltaY > 0 ? 1.12 : 1 / 1.12, e.offsetX / svgEl.clientWidth, e.offsetY / svgEl.clientHeight); }}, {{ passive: false }});
  document.getElementById('zin').onclick = () => zoom(1 / 1.25, 0.5, 0.5);
  document.getElementById('zout').onclick = () => zoom(1.25, 0.5, 0.5);
  document.getElementById('zfit').onclick = () => {{ vb = [0, 0, 1820, 1105]; apply(); }};
  svgEl.addEventListener('mousedown', e => drag = [e.clientX, e.clientY]);
  window.addEventListener('mouseup', () => drag = null);
  window.addEventListener('mousemove', e => {{
    if (!drag) return;
    vb[0] -= (e.clientX - drag[0]) * vb[2] / svgEl.clientWidth;
    vb[1] -= (e.clientY - drag[1]) * vb[3] / svgEl.clientHeight;
    drag = [e.clientX, e.clientY]; apply();
  }});
</script>
</body></html>
"""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    print(f"hexmap: {len(comms)} continents, {len(tiles)} tiles, {len(edges)} cross edges -> {OUT}")


if __name__ == "__main__":
    build()
