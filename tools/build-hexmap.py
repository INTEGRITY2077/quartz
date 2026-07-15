#!/usr/bin/env python3
"""build-hexmap.py — content/ 위키노트에서 HexMap 다층 렌즈 엔진 페이지를 파생한다.

HexMap 0.1.6 다섯 프레임(hexmap-map.pen)의 소비층 엔진 — 디자인은 0.1.6 문법만 쓴다:
- 개요: 대륙(core·adapters) + 모듈 타일. 신규 모듈은 스파이럴로 자동 영역 생성.
- 커뮤니티 렌즈(#/core, #/adapters): 모듈별 노트 육각 자동 배치.
- board 렌즈(#/core/board 등 모듈 단위): 시간축 lineage 필드 + 카드 + supersede 엣지
  + 확장 원장(SELECTED WIKINODE 4분면; 빈 필드는 '미연결' 정직 렌더).
- 위키노트가 새로 적재되면 재생성만으로 새 영역·새 렌즈가 자동 반영된다(하트비트 결합).
- Vocabulary는 지도에 올리지 않는다(유저 결정 2026-07-16). 파생값 손기입 금지.

출력: quartz/static/hexmap.html (자급자족 단일 파일, 해시 라우팅)
"""
from __future__ import annotations

import datetime
import json
import re
from collections import Counter
from pathlib import Path

import os

HERE = Path(__file__).resolve().parent.parent
CONTENT = Path(os.environ.get("HEXMAP_CONTENT", HERE / "content"))
OUT = Path(os.environ.get("HEXMAP_OUT", HERE / "quartz" / "static" / "hexmap.html"))

PALETTE = {
    "board": "#D9C87E", "condense": "#A5764F", "decision": "#C6B39A",
    "memory": "#AFC29B", "cli": "#655E54", "gates": "#8E86AB",
    "runtime": "#8A5F55", "publish": "#EAD9DB", "transport": "#5F8D7E",
    "seat": "#B98AA3", "seats": "#8B6F76", "telegram": "#9A6B52",
}
FALLBACK = ["#B9A88C", "#93A68E", "#A08CA6", "#8CA0A6", "#A6968C", "#9C8AA5"]
MOCK_XY = {
    "board": (800.15, 312), "condense": (935.25, 312), "gates": (1070.35, 312),
    "runtime": (1205.45, 312), "memory": (732.6, 429), "decision": (867.7, 429),
    "publish": (1002.8, 429), "transport": (1137.9, 429), "seat": (1273, 429),
    "cli": (935.25, 546), "seats": (1137.9, 663), "telegram": (1273, 663),
}
PILLS = {"core": (1047.52, 275.24, 66.56), "adapters": (1231.45, 626.24, 104)}

FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", re.DOTALL)
LINK_RE = re.compile(r"\[\[([^\]|#]+)")


def fm_get(fm: str, key: str) -> str:
    m = re.search(rf"^{key}:\s*(.*?)\s*$", fm, re.MULTILINE)
    return m.group(1).strip().strip("\"'") if m else ""


def fm_list(fm: str, key: str) -> list[str]:
    m = re.search(rf"^{key}:\s*\n((?:\s+-\s+.*\n?)+)", fm, re.MULTILINE)
    if not m:
        v = fm_get(fm, key)
        return [v] if v and v not in ("[]", "null") else []
    return [ln.strip().lstrip("-").strip().strip("\"'") for ln in m.group(1).splitlines() if ln.strip()]


def scan():
    """content/ -> {communities, notes, xedges, totals} 결정적 파생."""
    comm_bases = {
        "core": CONTENT / "Project" / "openarms" / "core",
        "adapters": CONTENT / "Project" / "openarms" / "adapters",
    }
    communities: dict[str, list[dict]] = {}
    notes: list[dict] = []

    for comm, base in comm_bases.items():
        if not base.exists():
            continue
        mods = []
        for d in sorted(p for p in base.iterdir() if p.is_dir()):
            files = sorted(d.rglob("*.md"))
            mod_notes = []
            for md in files:
                rel = md.relative_to(CONTENT).as_posix()
                text = md.read_text(encoding="utf-8")
                fmm = FM_RE.match(text)
                fm = fmm.group(1) if fmm else ""
                slug = md.stem
                if slug == "index":
                    continue
                summary = ""
                sm = re.search(r"## 한 줄 요약\s*\n+(.+)", text)
                if sm:
                    summary = sm.group(1).strip()
                # 관계는 연결(링크) 절에서만 추출한다 (20_관계-형식 계약)
                link_section = re.search(r"^## (?:링크|연결)\s*\n(.*?)(?=^## |\Z)",
                                         text, re.MULTILINE | re.DOTALL)
                link_src = link_section.group(1) if link_section else ""
                note = {
                    "comm": comm, "mod": d.name, "slug": slug,
                    "node_id": fm_get(fm, "node_id"),
                    "revision": fm_get(fm, "revision"),
                    "title": fm_get(fm, "title") or slug,
                    "type": fm_get(fm, "type"),
                    "status": fm_get(fm, "status"),
                    "created": fm_get(fm, "created"),
                    "updated": fm_get(fm, "updated"),
                    "supersedes": fm_list(fm, "supersedes"),
                    "sources": fm_list(fm, "sources"),
                    "tags": fm_list(fm, "tags"),
                    "summary": summary,
                    "path": rel,
                    "url": "/" + rel[:-3],
                    "links": sorted({m.group(1).strip().rstrip("/") for m in LINK_RE.finditer(link_src)}),
                }
                mod_notes.append(note)
                notes.append(note)
            if mod_notes or files:
                mods.append({"name": d.name, "count": len(mod_notes), "url": f"/Project/openarms/{comm}/{d.name}/"})
        communities[comm] = mods

    def locate(rel: str):
        parts = rel.split("/")
        if parts[0] == "Project" and len(parts) > 3 and parts[2] in ("core", "adapters"):
            return (parts[2], parts[3])
        return None

    agg = Counter()
    for n in notes:
        src = (n["comm"], n["mod"])
        for tgt in n["links"]:
            dst = locate(tgt)
            if dst and dst != src and dst[0] != src[0]:
                agg[(f"{src[0]}/{src[1]}", f"{dst[0]}/{dst[1]}")] += 1
    xedges = [{"src": k[0], "dst": k[1], "n": v} for k, v in agg.most_common(3)]
    total_notes = len(list(CONTENT.rglob("*.md")))
    return communities, notes, xedges, total_notes


def build():
    communities, notes, xedges, total_notes = scan()
    latest = max(p.stat().st_mtime for p in CONTENT.rglob("*.md"))
    generated = datetime.datetime.fromtimestamp(latest).strftime("%Y-%m-%d %H:%M")
    data = {
        "communities": communities,
        "notes": notes,
        "xedges": xedges,
        "mockXY": MOCK_XY,
        "pills": PILLS,
        "palette": PALETTE,
        "fallback": FALLBACK,
        "totals": {"notes": total_notes,
                   "modules": sum(len(m) for m in communities.values()),
                   "xlinks": sum(e["n"] for e in xedges)},
        "generated": generated,
    }
    payload = json.dumps(data, ensure_ascii=False)

    html = HTML_SHELL.replace("__DATA__", payload)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    print(f"hexmap engine: {len(communities)} continents, "
          f"{data['totals']['modules']} modules, {len(notes)} notes, {len(xedges)} xedges -> {OUT}")


# ── 0.1.6 문법 셸: 스타일 상수·렌더러 전부 목업 실측값 ──────────────────────
HTML_SHELL = r"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>HexMap — openarms</title>
<style>
  * { margin:0; box-sizing:border-box; }
  body { background:#FBFAF7; color:#26221A; font-family:'Noto Sans KR',sans-serif; height:100vh; display:flex; flex-direction:column; }
  header, footer { background:#FBFAF7; padding:0 26px; height:56px; flex:0 0 56px; display:flex; align-items:center; justify-content:space-between; }
  header { border-bottom:1px solid #E7E1D4; } footer { border-top:1px solid #E7E1D4; font-size:12.5px; color:#8A8578; }
  .brand { font-weight:700; font-size:17px; } .brand a { color:#26221A; text-decoration:none; }
  .pathbar { background:#FFF; border:1px solid #D8D2C4; border-radius:4px; height:40px; width:640px; display:flex; align-items:center; padding:0 14px; font-family:'Roboto Mono',monospace; font-size:13.5px; color:#55504E; gap:6px; }
  .pathbar a { color:#55504E; text-decoration:none; } .pathbar a:hover { color:#26221A; text-decoration:underline; }
  #sea { flex:1; background:#C3D3DC; overflow:hidden; position:relative; }
  svg#map { width:100%; height:100%; cursor:grab; } svg#map:active { cursor:grabbing; }
  .tile:hover polygon { stroke:#26221A; stroke-width:2.6; }
  #rail { position:absolute; left:16px; top:16px; width:390px; max-height:calc(100% - 250px); overflow:auto; background:#FFF; border:1px solid #E2DCCF; border-radius:8px; padding:21px; display:flex; flex-direction:column; gap:18px; }
  .rh { font-family:'Roboto Mono',monospace; font-size:14px; letter-spacing:.7px; color:#8A8578; margin-bottom:6px; }
  .tr { display:block; font-size:17px; color:#55504E; line-height:1.62; text-decoration:none; cursor:pointer; font-family:'Inter','Noto Sans KR',sans-serif; }
  .board-tree .tr { font-size:14px; font-family:'Noto Sans KR',sans-serif; }
  .tr.b { color:#26221A; font-weight:600; } .tr.accent { color:#7A3B2E; font-weight:600; }
  .tr.leaf:hover { color:#26221A; text-decoration:underline; }
  .tr.date { font-family:'Roboto Mono',monospace; font-size:12px; color:#7F9096; }
  .box { background:#FFF; border:1px solid #D8D2C4; border-radius:4px; padding:9px 12px; font-size:14px; color:#55504E; display:flex; justify-content:space-between; align-items:center; }
  .box.ph { color:#A8A090; }
  .btn { background:#EFEAE0; border-radius:4px; padding:10px 0; text-align:center; font-weight:600; font-size:14px; color:#55504E; text-decoration:none; display:block; cursor:pointer; }
  .st { display:flex; justify-content:space-between; font-size:13px; color:#55504E; line-height:1.8; }
  .st span:last-child { font-family:'Roboto Mono',monospace; color:#26221A; }
  #legend { position:absolute; left:16px; bottom:16px; background:#FFF; border:1px solid #E2DCCF; border-radius:8px; padding:13px 15px; max-width:560px; }
  #legend h2 { font-family:'Roboto Mono',monospace; font-size:11px; letter-spacing:.8px; color:#8A8578; margin-bottom:8px; }
  .chip { display:inline-block; margin:0 5px 6px 0; padding:2px 9px; border:1px solid #1783FF; border-radius:10px; background:#EAF3FF; color:#1783FF; font-family:'Roboto Mono',monospace; font-size:10.5px; font-weight:700; text-decoration:none; }
  .chip:hover { background:#1783FF; color:#fff; }
  #legend p { font-size:11px; color:#A15C5C; margin-top:4px; font-family:'Roboto Mono',monospace; }
  #zoomers { position:absolute; right:22px; top:20px; display:flex; flex-direction:column; gap:8px; }
  #zoomers button { width:44px; height:36px; background:#FFF; border:1px solid #E2DCCF; border-radius:8px; font-size:17px; color:#55504E; cursor:pointer; }
  #zbadge { position:absolute; right:12px; top:50%; background:#fff; border:1px solid #E2DCCF; border-radius:18px; padding:7px 15px; font-family:'Roboto Mono',monospace; font-size:13px; color:#55504E; }
  #minimap { position:absolute; right:16px; bottom:16px; width:234px; height:162px; background:#C7D7E3CC; border:1px solid #DED6C8; border-radius:6px; }
  /* 확장 원장 (0.1.6 expanded-ledger 실측) */
  #ledger { position:absolute; left:50%; transform:translateX(-50%); bottom:72px; width:1088px; max-width:calc(100% - 380px); height:230px; background:#F7FBFF; border:1.4px solid #1783FF; border-radius:10px; display:none; font-family:'Roboto Mono',monospace; }
  #ledger .accent { position:absolute; top:0; left:0; right:0; height:4px; background:#1783FF; border-radius:10px 10px 0 0; }
  #ledger .eyebrow { position:absolute; left:24px; top:18px; font-size:12px; font-weight:700; letter-spacing:.9px; color:#718792; }
  #ledger .title { position:absolute; left:24px; top:36px; font-family:'Noto Sans KR',sans-serif; font-size:22px; font-weight:700; color:#1A1A1A; }
  #ledger .status { position:absolute; top:38px; height:28px; padding:0 10px; display:flex; align-items:center; border-radius:14px; background:#EAF3FF; border:1.2px solid #1783FF; color:#1783FF; font-size:9.5px; font-weight:700; }
  #ledger .close { position:absolute; right:16px; top:16px; width:32px; height:32px; border:1px solid #D1D5DB; border-radius:6px; background:#FFF; cursor:pointer; color:#55504E; }
  #ledger .open { position:absolute; right:68px; top:35px; height:30px; padding:0 14px; display:flex; align-items:center; background:#1783FF; border-radius:6px; color:#FFF; font-size:10px; font-weight:700; text-decoration:none; }
  #ledger .col { position:absolute; top:78px; bottom:10px; font-size:9.5px; line-height:1.9; color:#1A1A1A; }
  #ledger .col h3 { font-size:11px; font-weight:700; letter-spacing:.8px; color:#718792; margin-bottom:6px; }
  #ledger .col .missing { color:#A15C5C; font-weight:600; }
  #ledger .col .blue { color:#1783FF; font-weight:700; }
  #ledger .col .amber { color:#B45309; font-weight:700; }
  #ledger .div { position:absolute; top:78px; height:132px; width:1px; background:#D1D5DB; }
  .lcard { cursor:pointer; }
  .lcard:hover rect.body { stroke-width:2.6; }
</style></head><body>
<header><div class="brand"><a href="/">openarms</a></div><div class="pathbar" id="pathbar"></div><div style="width:120px"></div></header>
<div id="sea">
  <svg id="map" viewBox="0 0 1820 1105" xmlns="http://www.w3.org/2000/svg"></svg>
  <div id="rail"></div>
  <div id="zoomers"><button id="zin">+</button><button id="zout">−</button><button id="zfit" title="fit">⛶</button></div>
  <div id="zbadge">1.0x</div>
  <div id="legend"></div>
  <div id="ledger"></div>
  <svg id="minimap" viewBox="0 0 1820 1105" preserveAspectRatio="xMidYMid meet"></svg>
</div>
<footer><span>HexMap 0.1.6 문법 · 소비 표면 — 정본은 위키노트에 있다</span><span id="gen"></span></footer>
<script>
const D = __DATA__;
const INK="#26221A", PAPER="#FBFAF7";
const lum = h => { h=h.replace('#',''); return .299*parseInt(h.slice(0,2),16)+.587*parseInt(h.slice(2,4),16)+.114*parseInt(h.slice(4,6),16); };
const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;');
const modColor = m => D.palette[m] || D.fallback[[...m].reduce((a,c)=>a+c.charCodeAt(0),0)%D.fallback.length];

function hexPts(x,y,s){ const cx=x+s/2, cy=y+s/2, r=s/2, p=[];
  for(let i=0;i<6;i++){ const a=Math.PI/180*60*i; p.push((cx+r*Math.cos(a)).toFixed(1)+','+(cy+r*Math.sin(a)).toFixed(1)); }
  return p.join(' '); }

function* spiral(){ yield [0,0]; let ring=1;
  const dirs=[[1,0],[0,1],[-1,1],[-1,0],[0,-1],[1,-1]];
  while(true){ let q=0,r=-ring;
    for(const d of dirs) for(let i=0;i<ring;i++){ yield [q,r]; q+=d[0]; r+=d[1]; }
    ring++; } }

function axial(q,r,cx,cy,R){ return [cx+R*1.5*q*1.005, cy+R*Math.sqrt(3)*(r+q/2)*1.005]; }

function hexBackground(){ const s3=Math.sqrt(3), br=78, parts=[];
  for(let row=0, y=-br; y<1105+br; row++, y+=br*s3/2)
    for(let x=-br+(row%2?br*1.5:0); x<1820+br; x+=br*3){
      parts.push('M'+(x+br).toFixed(0)+' '+y.toFixed(0));
      for(let i=1;i<7;i++){ const a=Math.PI/180*60*i;
        parts.push('L'+(x+br*Math.cos(a)).toFixed(0)+' '+(y+br*Math.sin(a)).toFixed(0)); } }
  return '<path d="'+parts.join(' ')+'" fill="none" stroke="#6E879329" stroke-width="0.8"/>'; }

function tileSvg(x,y,size,fill,label,href,dataAttr){
  const txt = lum(fill)<140?PAPER:INK, dot = txt===PAPER?'#FBFAF7DD':'#26221A99';
  const fs = size>=150?18.5:(size>=110?14:11.5), inner = href?`href="${href}"`:'';
  const lbl = label.length>Math.floor(size/9)?label.slice(0,Math.floor(size/9)-1)+'…':label;
  return `<a ${inner}><g class="tile" ${dataAttr||''}>
    <polygon points="${hexPts(x,y,size)}" fill="${fill}" stroke="#26221A33" stroke-width="1.1"/>
    <circle cx="${x+size/2}" cy="${y+size*0.4}" r="${size*0.029}" fill="${dot}"/>
    <text x="${x+size/2}" y="${y+size*0.63}" text-anchor="middle" fill="${txt}" font-size="${fs}" font-weight="700" font-family="JetBrains Mono,monospace">${esc(lbl)}</text>
  </g></a>`; }

function pillSvg(px,py,pw,label,href){
  const a1 = href?`<a href="${href}">`:'<a>';
  return `${a1}<g style="cursor:pointer"><rect x="${px}" y="${py}" rx="19.76" width="${pw}" height="39.52" fill="#FFFFFF80" stroke="${INK}" stroke-width="3"/>
    <text x="${px+pw/2}" y="${py+26}" text-anchor="middle" fill="${INK}" font-size="15" font-weight="700" font-family="JetBrains Mono,monospace">${esc(label)}</text></g></a>`; }

// ── 렌즈 1: 개요 ──────────────────────────────────────────────────────────
function renderOverview(){
  const svg=[hexBackground()], tiles={};
  const extra={core:[800.15,780], adapters:[1408.1,663]};
  for(const comm in D.communities){
    for(const m of D.communities[comm]){
      let xy = D.mockXY[m.name];
      if(!xy){ xy=[...extra[comm]]; extra[comm][0]+=135.1; }
      tiles[comm+'/'+m.name]=[xy[0]+78, xy[1]+78];
      svg.push(tileSvg(xy[0],xy[1],156,modColor(m.name),m.name,'#/'+comm+'/'+m.name,''));
    }
  }
  for(const e of D.xedges){
    const a=tiles[e.src], b=tiles[e.dst]; if(!a||!b) continue;
    const d=Math.hypot(b[0]-a[0],b[1]-a[1]), ux=(b[0]-a[0])/d, uy=(b[1]-a[1])/d;
    const x1=a[0]+ux*62,y1=a[1]+uy*62,x2=b[0]-ux*62,y2=b[1]-uy*62;
    const w=1.8+1.5*e.n/D.xedges[0].n;
    svg.splice(1,0,`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="#26221A99" stroke-width="${w}" stroke-linecap="round"/>`);
    const mx=(x1+x2)/2,my=(y1+y2)/2;
    svg.push(`<g><rect x="${mx-40}" y="${my-11}" rx="10" width="80" height="21" fill="#FFF" stroke="#26221A33"/>
      <text x="${mx}" y="${my+4}" text-anchor="middle" fill="${INK}" font-size="10" font-family="Roboto Mono,monospace">links · ${e.n}</text></g>`);
  }
  for(const comm in D.pills){ if(!D.communities[comm]) continue;
    const [px,py,pw]=D.pills[comm];
    svg.push(pillSvg(px,py,pw,comm,'#/'+comm)); }
  const regions={};
  for(const key in tiles){ const comm=key.split('/')[0], [x,y]=tiles[key];
    if(!regions[comm]) regions[comm]=[x,y,x,y];
    const r=regions[comm];
    r[0]=Math.min(r[0],x-100); r[1]=Math.min(r[1],y-100);
    r[2]=Math.max(r[2],x+100); r[3]=Math.max(r[3],y+100); }
  window.__regions={kind:'comm', boxes:regions};
  return svg.join('');
}

// ── 렌즈 2: 커뮤니티 (모듈별 노트 자동 배치) ─────────────────────────────
function renderCommunity(comm){
  const svg=[hexBackground()], mods=D.communities[comm]||[];
  const R=62, centers={}; // 모듈 클러스터 중심을 스파이럴로
  const superCenter=[950,560], sg=spiral();
  for(const m of mods){ const [q,r]=sg.next().value;
    centers[m.name]=axial(q*3.4,r*3.4,superCenter[0],superCenter[1],R); }
  for(const m of mods){
    const c=centers[m.name], fill=modColor(m.name);
    const ns=D.notes.filter(n=>n.comm===comm&&n.mod===m.name)
      .sort((a,b)=>((a.created||'')+a.slug).localeCompare((b.created||'')+b.slug));
    const g=spiral();
    if(!ns.length){ const [q,r]=g.next().value, [x,y]=axial(q,r,c[0],c[1],R);
      svg.push(tileSvg(x-R,y-R,R*2,fill,m.name,m.url,'')); }
    for(const n of ns){ const [q,r]=g.next().value, [x,y]=axial(q,r,c[0],c[1],R);
      svg.push(tileSvg(x-R,y-R,R*2,fill,n.slug,'#/'+comm+'/'+m.name,'')); }
    svg.push(pillSvg(c[0]-14-m.name.length*5.5, c[1]-R*2.6, 28+m.name.length*11, m.name, '#/'+comm+'/'+m.name));
  }
  const boxes={};
  for(const m of mods){ const c=centers[m.name];
    boxes[m.name]=[c[0]-R*2.8, c[1]-R*2.8, c[0]+R*2.8, c[1]+R*2.8]; }
  window.__regions={kind:'mod', comm, boxes};
  return svg.join('');
}

// ── 렌즈 3: board (시간축 lineage 필드, 0.1.6 board lens 실측) ────────────
function boardData(comm,mod){
  const ns=D.notes.filter(n=>n.comm===comm&&n.mod===mod&&n.slug!=='index');
  const dates=[...new Set(ns.map(n=>n.created||'미상'))].sort();
  return {ns,dates};
}
function renderBoard(comm,mod){
  const {ns,dates}=boardData(comm,mod);
  const svg=['<rect width="1820" height="1105" fill="#C3D3DC"/>'];
  const x0=550, dx=Math.min(260,Math.max(180,1000/Math.max(1,dates.length-1)));
  const colX={}; dates.forEach((d,i)=>colX[d]=x0+i*dx);
  svg.push(`<rect x="${x0}" y="116" width="${dx*Math.max(1,dates.length-1)||200}" height="2" fill="#71879266"/>`);
  dates.forEach(d=>{
    const cur = d===dates[dates.length-1];
    svg.push(`<rect x="${colX[d]}" y="128" width="${cur?2:1}" height="790" fill="${cur?'#1783FF66':'#77909B45'}"/>`);
    svg.push(`<text x="${colX[d]}" y="100" text-anchor="middle" fill="${cur?'#1783FF':'#7F9096'}" font-size="13" font-weight="${cur?700:600}" font-family="Roboto Mono,monospace">${esc(d.slice(5))}</text>`);
  });
  const rowY={}, cards={};
  ns.forEach(n=>{
    const d=n.created||'미상'; rowY[d]=(rowY[d]||163);
    const x=colX[d]||x0, y=rowY[d]; rowY[d]+=90;
    cards[n.slug]=[x,y];
    const cur=n.status==='current', st=cur?'#1783FF':'#99ADD1', sw=cur?2:1;
    svg.push(`<g class="lcard" data-slug="${esc(n.slug)}">
      <rect class="body" x="${x}" y="${y}" rx="10" width="206" height="60" fill="#F7FBFF" stroke="${st}" stroke-width="${sw}"/>
      <text x="${x+14}" y="${y+26}" fill="#1A1A1A" font-size="12.5" font-weight="600" font-family="Noto Sans KR,sans-serif">${esc(n.title.length>14?n.title.slice(0,13)+'…':n.title)}</text>
      <text x="${x+14}" y="${y+45}" fill="${cur?'#1783FF':'#8A8578'}" font-size="9" font-weight="600" font-family="Roboto Mono,monospace">${cur?'current':(n.status||'미연결')}</text>
    </g>`);
  });
  ns.forEach(n=>{ n.supersedes.forEach(p=>{
    const a=cards[p], b=cards[n.slug]; if(!a||!b) return;
    const x1=a[0]+206,y1=a[1]+30,x2=b[0],y2=b[1]+30;
    svg.push(`<path d="M${x1} ${y1} C ${x1+40} ${y1}, ${x2-40} ${y2}, ${x2} ${y2}" fill="none" stroke="#99ADD1" stroke-width="2.2"/>`);
    const mx=(x1+x2)/2, my=(y1+y2)/2;
    svg.push(`<g><rect x="${mx-38}" y="${my-12}" rx="12" width="76" height="24" fill="#1783FF" stroke="#1783FF" stroke-width="1.2"/>
      <text x="${mx}" y="${my+4}" text-anchor="middle" fill="#FFF" font-size="10.5" font-weight="700" font-family="Roboto Mono,monospace">supersede</text></g>`);
  });});
  return svg.join('');
}

// 확장 원장 (0.1.6 4분면; 빈 필드 = 미연결)
function showLedger(n){
  const el=document.getElementById('ledger');
  const f=(v,cls)=>v?`<span class="${cls||''}">${esc(v)}</span>`:'<span class="missing">미연결</span>';
  const preds=n.supersedes.length?n.supersedes.map(p=>`← ${esc(p)}`).join('<br>'):'<span class="missing">미연결</span>';
  el.innerHTML=`<div class="accent"></div>
    <div class="eyebrow">SELECTED WIKINODE</div>
    <div class="title" id="lg-title">${esc(n.title)}</div>
    <div class="status" id="lg-status" style="left:${24+n.title.length*22+16}px">${esc(n.status||'미연결')}</div>
    <a class="open" href="${n.url}">Open note ↗</a>
    <button class="close" onclick="document.getElementById('ledger').style.display='none'">✕</button>
    <div class="div" style="left:470px"></div><div class="div" style="left:690px"></div><div class="div" style="left:890px"></div>
    <div class="col" style="left:24px;width:430px"><h3>WIKINOTE</h3>
      description · ${f(n.summary)}<br>type · ${f(n.type)} &nbsp; tags · ${f(n.tags.join(', '))}<br>note_path · ${f(n.path)}</div>
    <div class="col" style="left:494px;width:180px"><h3>LINEAGE</h3>
      event_id · <span class="missing">미연결</span><br>event · ${n.supersedes.length?'<span class="blue">supersede</span>':'<span class="missing">미연결</span>'}<br>${preds}<br><span class="amber">→ output · this node_id</span></div>
    <div class="col" style="left:714px;width:160px"><h3>TIME</h3>
      valid_from · ${f(n.created)}<br>valid_to · ${n.status==='current'?'<span class="blue">current</span>':f(n.status)}<br>recorded_at · ${f(n.updated)}<br>time_lineage · <span class="missing">미연결</span></div>
    <div class="col" style="left:914px;width:160px"><h3>TRACE</h3>
      ${n.node_id?`node_id · <span class="blue">${esc(n.node_id)}</span> r${esc(n.revision||'1')}`:'<span class="amber">node_id · 신규 발급</span>'}<br>sources · ${f(n.sources.join('; '))}<br>content_hash · <span class="missing">미연결</span><br>provenance · <span class="missing">미연결</span></div>`;
  el.style.display='block';
}

// ── rail / legend / pathbar / minimap ────────────────────────────────────
function railOverview(){
  let rows='<div class="tr b">▾ Project</div><div class="tr b" style="padding-left:10px">▾ openarms</div>';
  for(const comm in D.communities){
    rows+=`<div class="tr accent" style="padding-left:20px" onclick="location.hash='#/${comm}'">▾ ${comm}</div>`;
    for(const m of D.communities[comm]) rows+=`<a class="tr leaf" style="padding-left:34px" href="#/${comm}/${m.name}">▪ ${esc(m.name)}</a>`;
  }
  rows+='<a class="tr b" href="/Vocabulary/">▸ Vocabulary</a>';
  return rows;
}
function railBoard(comm,mod){
  const {ns,dates}=boardData(comm,mod);
  let rows=`<div class="tr b">▾ Project</div><div class="tr b" style="padding-left:10px">▾ openarms</div>
    <div class="tr accent" style="padding-left:20px" onclick="location.hash='#/${comm}'">▾ ${comm}</div>
    <div class="tr accent" style="padding-left:34px;font-weight:700">▾ ${esc(mod)}</div>`;
  for(const d of dates){ rows+=`<div class="tr date" style="padding-left:48px">${esc(d)}</div>`;
    for(const n of ns.filter(x=>(x.created||'미상')===d))
      rows+=`<a class="tr leaf" style="padding-left:64px" href="javascript:void(0)" data-slug="${esc(n.slug)}" onclick="showLedger(window.__notes[this.dataset.slug])">▪ ${esc(n.title.length>16?n.title.slice(0,15)+'…':n.title)}</a>`; }
  rows+='<a class="tr b" href="/Vocabulary/">▸ Vocabulary</a>';
  return rows;
}
function railCommon(rows, board){
  return `<div class="${board?'board-tree':''}"><div class="rh">tree</div>${rows}</div>
    <div><div class="rh">wiki search</div>
      <div class="box"><span>openarms</span><span>▾</span></div>
      <div class="box ph" style="margin-top:8px">search: module / doc…</div>
      <a class="btn" href="/" style="margin-top:8px">search</a></div>
    <div><div class="rh">stats</div>
      <div class="st"><span>notes</span><span>${D.totals.notes}</span></div>
      <div class="st"><span>modules</span><span>${D.totals.modules}</span></div>
      <div class="st"><span>cross links</span><span>${D.totals.xlinks}</span></div></div>`;
}
const VOCAB=['supersede','supports','refutes','contains','observed','inferred','ambiguous','edge-weight','pending','current'];
const EVENTS=['revise','derive','supersede','merge','split','retire','reclassify'];
function legendHtml(kind){
  const chips=t=>`<a class="chip" href="/Vocabulary/graph/${t}">${t}</a>`;
  if(kind==='board')
    return `<h2>EDGE · EVENT GRAMMAR</h2><div>${EVENTS.map(chips).join('')}</div>
      <p>edge_status · edge_weight 미연결 — published snapshot 계약 착지 전.<br>supersede 선은 frontmatter 계보의 투영이다.</p>`;
  return `<h2>TYPED EDGES · VOCABULARY</h2><div>${VOCAB.map(chips).join('')}</div>
    <p>edge_status · edge_weight 미연결 — published snapshot 계약 착지 전.<br>현재 선은 노트 링크 집계의 투영이다.</p>`;
}
function pathbarHtml(parts){
  let html='<a href="#/">openarms</a>', acc='';
  for(const p of parts){ acc+='/'+p; html+=` / <a href="#${acc}">${esc(p)}</a>`; }
  return html;
}

// ── 라우터 ────────────────────────────────────────────────────────────────
window.__notes={}; D.notes.forEach(n=>window.__notes[n.slug]=n);
let vb=[0,0,1820,1105];
function route(){
  const h=location.hash.replace(/^#\/?/,''), parts=h?h.split('/'):[];
  const map=document.getElementById('map'), rail=document.getElementById('rail'), legend=document.getElementById('legend');
  document.getElementById('ledger').style.display='none';
  let svgBody='', railRows='', legendKind='overview', crumbs=[];
  if(parts.length===0){ svgBody=renderOverview(); railRows=railOverview(); }
  else if(parts.length===1 && D.communities[parts[0]]){ svgBody=renderCommunity(parts[0]); railRows=railOverview(); crumbs=[parts[0]]; }
  else if(parts.length===2){ svgBody=renderBoard(parts[0],parts[1]); railRows=railBoard(parts[0],parts[1]); legendKind='board'; crumbs=parts; }
  else { svgBody=renderOverview(); railRows=railOverview(); }
  map.innerHTML=svgBody;
  document.getElementById('minimap').innerHTML=svgBody+`<rect id="mmview" fill="none" stroke="#26221A" stroke-width="14"/>`;
  rail.innerHTML=railCommon(railRows, parts.length===2);
  legend.innerHTML=legendHtml(legendKind);
  document.getElementById('pathbar').innerHTML=pathbarHtml(crumbs);
  map.querySelectorAll('.lcard').forEach(el=>el.addEventListener('click',()=>showLedger(window.__notes[el.dataset.slug])));
  window.__lensParts=parts.length===1&&!D.communities[parts[0]]?[]:parts;
  if(parts.length>=2) window.__regions={kind:'board', comm:parts[0]};
  vb=[0,0,1820,1105]; apply();
}
window.addEventListener('hashchange',route);

// 시맨틱 줌 — 임계 배율에서 렌즈 자동 스위칭 (discrete lens 스냅)
let lastSwitch=0;
function checkLens(){
  if(Date.now()-lastSwitch<700) return;
  const scale=1820/vb[2], cx=vb[0]+vb[2]/2, cy=vb[1]+vb[3]/2;
  const R=window.__regions||{}, parts=window.__lensParts||[];
  const hit=boxes=>{ for(const k in boxes){ const b=boxes[k];
    if(cx>=b[0]&&cx<=b[2]&&cy>=b[1]&&cy<=b[3]) return k; } return null; };
  let target=null;
  if(parts.length===0 && R.kind==='comm' && scale>=2.2){
    const k=hit(R.boxes); if(k) target='#/'+k;
  } else if(parts.length===1 && R.kind==='mod'){
    if(scale>=2.4){ const k=hit(R.boxes); if(k) target='#/'+R.comm+'/'+k; }
    else if(scale<=0.72) target='#/';
  } else if(parts.length>=2 && scale<=0.72){
    target='#/'+parts[0];
  }
  if(target && '#'+ (location.hash.replace(/^#/,'')||'/') !== target){
    lastSwitch=Date.now(); location.hash=target;
  }
}

// ── 뷰포트 (zoom/pan/minimap 동기화) ──────────────────────────────────────
const svgEl=document.getElementById('map'), badge=document.getElementById('zbadge');
function apply(){ svgEl.setAttribute('viewBox',vb.join(' '));
  badge.textContent=(1820/vb[2]).toFixed(1)+'x';
  const mm=document.getElementById('mmview');
  if(mm){ mm.setAttribute('x',vb[0]); mm.setAttribute('y',vb[1]); mm.setAttribute('width',vb[2]); mm.setAttribute('height',vb[3]); } }
function zoom(k,ox,oy){ const nw=Math.min(3600,Math.max(450,vb[2]*k));
  const mx=vb[0]+ox*vb[2], my=vb[1]+oy*vb[3];
  vb=[mx-ox*nw, my-oy*nw*1105/1820, nw, nw*1105/1820]; apply(); checkLens(); }
svgEl.addEventListener('wheel',e=>{ e.preventDefault(); zoom(e.deltaY>0?1.12:1/1.12, e.offsetX/svgEl.clientWidth, e.offsetY/svgEl.clientHeight); },{passive:false});
document.getElementById('zin').onclick=()=>zoom(1/1.25,.5,.5);
document.getElementById('zout').onclick=()=>zoom(1.25,.5,.5);
document.getElementById('zfit').onclick=()=>{ vb=[0,0,1820,1105]; apply(); };
let drag=null;
svgEl.addEventListener('mousedown',e=>drag=[e.clientX,e.clientY]);
window.addEventListener('mouseup',()=>drag=null);
window.addEventListener('mousemove',e=>{ if(!drag) return;
  vb[0]-=(e.clientX-drag[0])*vb[2]/svgEl.clientWidth;
  vb[1]-=(e.clientY-drag[1])*vb[3]/svgEl.clientHeight;
  drag=[e.clientX,e.clientY]; apply(); });

document.getElementById('gen').textContent='content sync '+D.generated;
route();
</script>
</body></html>
"""

if __name__ == "__main__":
    build()
