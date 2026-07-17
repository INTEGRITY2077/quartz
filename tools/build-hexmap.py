#!/usr/bin/env python3
"""build-hexmap.py v3 — 디자인-바인딩 엔진.

원리 (유저 지시 2026-07-16: 0.1.6 디자인 중심 구현):
- 픽셀의 정본 = Pencil export (tools/design-export). 이 스크립트는 디자인을 그리지 않는다.
- 다섯 프레임(HexMap 0.1.6 기본/core/adapters/board/expanded ledger)을 <template>으로 embed.
- 엔진의 몫은 세 가지뿐: ① 라이브 위키노트를 data-pencil-name 앵커에 결속
  ② 디자인에 없는 신규 노트는 기존 타일·카드 마크업을 복제해 append (50 계약 A2)
  ③ 렌즈 라우팅 + 시맨틱 줌.
- 관계는 연결(링크) 절에서만 (20 계약). node_id = frontmatter oa:wiki:* (05 계약).

출력: quartz/static/hexmap.html
"""
from __future__ import annotations

import datetime
import json
import os
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
CONTENT = Path(os.environ.get("HEXMAP_CONTENT", HERE / "content"))
EXPORT = Path(os.environ.get("HEXMAP_EXPORT", HERE / "tools" / "design-export"))
OUT = Path(os.environ.get("HEXMAP_OUT", HERE / "quartz" / "static" / "hexmap.html"))

FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", re.DOTALL)
LINK_RE = re.compile(r"\[\[([^\]|#]+)")
FRAME_KEYS = {
    "HexMap 0.1.6": "overview",
    "HexMap 0.1.6 — core lens": "core",
    "HexMap 0.1.6 — adapters lens": "adapters",
    "HexMap 0.1.6 — board lens": "board",
    "HexMap 0.1.6 — board lens — expanded ledger": "ledger",
}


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
    comm_bases = {
        "core": CONTENT / "Project" / "openarms" / "core",
        "adapters": CONTENT / "Project" / "openarms" / "adapters",
    }
    communities, notes = {}, []
    for comm, base in comm_bases.items():
        if not base.exists():
            continue
        mods = []
        for d in sorted(p for p in base.iterdir() if p.is_dir()):
            files = sorted(d.rglob("*.md"))
            count = 0
            for md in files:
                if md.stem == "index":
                    continue
                text = md.read_text(encoding="utf-8")
                fmm = FM_RE.match(text)
                fm = fmm.group(1) if fmm else ""
                sm = re.search(r"## 한 줄 요약\s*\n+(.+)", text)
                sec = re.search(r"^## (?:링크|연결)\s*\n(.*?)(?=^## |\Z)", text, re.MULTILINE | re.DOTALL)
                rel = md.relative_to(CONTENT).as_posix()
                notes.append({
                    "comm": comm, "mod": d.name, "slug": md.stem,
                    "node_id": fm_get(fm, "node_id"), "revision": fm_get(fm, "revision"),
                    "title": fm_get(fm, "title") or md.stem,
                    "type": fm_get(fm, "type"), "status": fm_get(fm, "status"),
                    "created": fm_get(fm, "created"), "updated": fm_get(fm, "updated"),
                    "supersedes": fm_list(fm, "supersedes"), "sources": fm_list(fm, "sources"),
                    "tags": fm_list(fm, "tags"),
                    "summary": sm.group(1).strip() if sm else "",
                    "path": rel, "url": "/" + rel[:-3],
                    "links": sorted({m.group(1).strip().rstrip("/")
                                     for m in LINK_RE.finditer(sec.group(1) if sec else "")}),
                })
                count += 1
            if files:
                mods.append({"name": d.name, "count": count,
                             "url": f"/Project/openarms/{comm}/{d.name}/"})
        communities[comm] = mods
    return communities, notes


def split_frames(html: str) -> dict[str, str]:
    """export에서 top-level 프레임 div를 data-pencil-name으로 분리 (div 균형 파싱)."""
    frames = {}
    for name, key in FRAME_KEYS.items():
        marker = f'data-pencil-name="{name}"'
        i = html.find(marker)
        if i < 0:
            raise SystemExit(f"export에 프레임 없음: {name}")
        start = html.rfind("<div", 0, i)
        depth, j = 0, start
        token = re.compile(r"<div\b[^>]*?(/?)>|</div>")
        while j < len(html):
            m = token.search(html, j)
            if not m:
                break
            if m.group(0) == "</div>":
                depth -= 1
            elif m.group(1) != "/":  # 자기닫힘 <div ... />는 깊이 불변
                depth += 1
            j = m.end()
            if depth == 0:
                break
        frames[key] = html[start:j]
    # 무결성: 각 템플릿에 프레임 마커가 정확히 1개여야 한다 (파싱 오염 = 이중 렌더 사고)
    for key, body in frames.items():
        n = body.count('data-pencil-name="HexMap')
        if n != 1:
            raise SystemExit(f"프레임 분리 오염: {key} 안에 프레임 마커 {n}개")
    return frames


def build():
    export_html = EXPORT.read_text(encoding="utf-8")
    frames = split_frames(export_html)
    head = re.search(r"<head>(.*?)</head>", export_html, re.DOTALL).group(1)
    communities, notes = scan()
    latest = max(p.stat().st_mtime for p in CONTENT.rglob("*.md"))
    data = {
        "communities": communities, "notes": notes,
        "totals": {"notes": len(list(CONTENT.rglob("*.md"))),
                   "modules": sum(len(m) for m in communities.values())},
        "generated": datetime.datetime.fromtimestamp(latest).strftime("%Y-%m-%d %H:%M"),
    }
    templates = "\n".join(
        f'<template id="lens-{k}">{v}</template>' for k, v in frames.items())
    html = (SHELL
            .replace("__HEAD__", head)
            .replace("__TEMPLATES__", templates)
            .replace("__DATA__", json.dumps(data, ensure_ascii=False)))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    print(f"hexmap v3 (design-bound): frames={list(frames)} notes={len(notes)} -> {OUT}")


SHELL = r"""<!doctype html>
<html lang="ko"><head>__HEAD__
<style>
  html,body { height:100%; overflow:hidden; background:#FBFAF7; }
  #stage-wrap { position:fixed; inset:0; overflow:hidden; background:#FBFAF7; }
  #stage { position:absolute; transform-origin:0 0; }
  [data-hx-link] { cursor:pointer; }
  [data-hx-link]:hover { filter:brightness(0.96); }
</style>
</head><body>
__TEMPLATES__
<div id="stage-wrap"><div id="stage"></div></div>
<script>
const D = __DATA__;
const byName = (root,n)=>root.querySelector(`[data-pencil-name="${CSS.escape(n)}"]`);
const allName = (root,sel)=>[...root.querySelectorAll(`[data-pencil-name${sel}]`)];
window.__notes={}; D.notes.forEach(n=>window.__notes[n.comm+'/'+n.mod+'/'+n.slug]=n);

// HEX_LATTICE_MODEL_START
const HEX_RADIUS=78;
const HEX_STEP_X=135.1;
const HEX_STEP_Y=117;
const HEX_ORIGIN_X=878.15;
const HEX_ORIGIN_Y=390;
const WIKIGRAPH_LOGO_PATH='M10 0L18.66 5V15L10 20L1.34 15V5ZM10 0V10M1.34 10H18.66M10 10L1.34 15M10 10L18.66 15M10 10V20';
function latticePhaseForLens(key){
  return key==='core'?HEX_STEP_X/2:0;
}
function hexCenter(column,row,phaseX=HEX_STEP_X/2){
  const evenRow=((row%2)+2)%2===0;
  const shift=evenRow?phaseX:HEX_STEP_X/2-phaseX;
  const x=HEX_ORIGIN_X+column*HEX_STEP_X+shift;
  const y=HEX_ORIGIN_Y+row*HEX_STEP_Y;
  return {x:Math.round(x*100)/100,y:Math.round(y*100)/100};
}
function buildTriangulatedHexLattice(width,height,padX,padY,phaseX=HEX_STEP_X/2){
  const halfX=HEX_STEP_X/2, halfY=HEX_STEP_Y/3;
  const centers=[];
  let outlinePath='', spokePath='';
  const minRow=Math.floor((-padY-HEX_ORIGIN_Y-HEX_RADIUS)/HEX_STEP_Y)-1;
  const maxRow=Math.ceil((height+padY-HEX_ORIGIN_Y+HEX_RADIUS)/HEX_STEP_Y)+1;
  const minColumn=Math.floor((-padX-HEX_ORIGIN_X-HEX_RADIUS)/HEX_STEP_X)-2;
  const maxColumn=Math.ceil((width+padX-HEX_ORIGIN_X+HEX_RADIUS)/HEX_STEP_X)+2;
  for(let row=minRow;row<=maxRow;row++){
    for(let column=minColumn;column<=maxColumn;column++){
      const world=hexCenter(column,row,phaseX);
      if(world.x<-padX-HEX_RADIUS||world.x>width+padX+HEX_RADIUS) continue;
      if(world.y<-padY-HEX_RADIUS||world.y>height+padY+HEX_RADIUS) continue;
      const cx=world.x+padX, cy=world.y+padY;
      const vertices=[
        [cx,cy-HEX_RADIUS],
        [cx+halfX,cy-halfY],
        [cx+halfX,cy+halfY],
        [cx,cy+HEX_RADIUS],
        [cx-halfX,cy+halfY],
        [cx-halfX,cy-halfY],
      ];
      centers.push({x:world.x,y:world.y,column,row});
      outlinePath+='M'+vertices.map(([x,y])=>`${x.toFixed(2)} ${y.toFixed(2)}`).join('L')+'Z';
      for(const [x,y] of vertices) spokePath+=`M${cx.toFixed(2)} ${cy.toFixed(2)}L${x.toFixed(2)} ${y.toFixed(2)}`;
    }
  }
  return {centers,outlinePath,spokePath};
}
const latticeCache=new Map();
function cachedLatticeForLens(key,width,height,padX,padY){
  const phase=latticePhaseForLens(key);
  const cacheKey=[width,height,padX,padY,phase].join(':');
  if(!latticeCache.has(cacheKey)){
    latticeCache.set(cacheKey,buildTriangulatedHexLattice(width,height,padX,padY,phase));
  }
  return latticeCache.get(cacheKey);
}
// HEX_LATTICE_MODEL_END

// ── 렌즈 스테이지: 디자인 프레임 clone + 스케일 ──────────────────────────
const stage=document.getElementById('stage'), wrap=document.getElementById('stage-wrap');
let scale=1, tx=0, ty=0, lensKey='overview', lensParts=[];
let pendingCamera=null;
function fitAll(){ scale=Math.min(innerWidth/1820, innerHeight/1213); tx=(innerWidth-1820*scale)/2; ty=(innerHeight-1213*scale)/2; applyT(); }
function fit(){ // 초기 뷰 = 폭 맞춤: 목업 한 장이 통째로 보인다. 세로 여유가 있으면 수직 중앙.
  scale=innerWidth/1820;
  tx=0; ty=Math.max(0,(innerHeight-1213*scale)/2); applyT(); }
function applyT(){ stage.style.transform=`translate(${tx}px,${ty}px) scale(${scale})`; }
addEventListener('resize', fit);

function mount(key, parts){
  const cameraHandoff=pendingCamera;
  pendingCamera=null;
  const sourceLens=cameraHandoff&&cameraHandoff.sourceLens;
  const outgoingRoot=cameraHandoff&&stage.firstElementChild;
  lensKey=key; lensParts=parts||[];
  if(!cameraHandoff){
    if(wheelFrame){ cancelAnimationFrame(wheelFrame); wheelFrame=0; }
    wheelDelta=0; wheelX=0; wheelY=0;
  }
  stage.innerHTML='';
  stage.appendChild(document.getElementById('lens-'+key).content.cloneNode(true));
  const root=stage.firstElementChild;
  root.style.position='absolute'; root.style.left='0px'; root.style.top='0px';
  if(outgoingRoot){
    outgoingRoot.style.pointerEvents='none';
    outgoingRoot.style.zIndex='1';
    stage.appendChild(outgoingRoot);
  }
  bind(root, key, parts);
  // 줌은 필드 내부만: 필드 자식을 래퍼로 감싸 래퍼에만 변환을 건다 (크롬 고정)
  fieldEl=root.querySelector('[data-pencil-name="hex-field"],[data-pencil-name="lineage-ledger-field"]');
  fieldInner=null;
  if(fieldEl){
    fieldInner=document.createElement('div');
    fieldInner.style.cssText='position:absolute;left:0;top:0;width:100%;height:100%;transform-origin:0 0;';
    while(fieldEl.firstChild) fieldInner.appendChild(fieldEl.firstChild);
    fieldEl.appendChild(fieldInner);
    fieldEl.style.overflow='hidden';
    // 배경과 노드는 같은 격자 모델을 사용한다. 각 배경 육각은 여섯 삼각형으로 분할된다.
    fieldInner.querySelectorAll('[data-pencil-name^="background:"]').forEach(bg=>bg.remove());
    const CW=1820+2*PADX, CH=1105+2*PADY;
    const lattice=cachedLatticeForLens(key,1820,1105,PADX,PADY);
    const bgsvg=document.createElementNS('http://www.w3.org/2000/svg','svg');
    bgsvg.setAttribute('data-pencil-name','background:runtime-triangulated-lattice');
    bgsvg.setAttribute('data-wikigraph-lattice','triangulated');
    bgsvg.setAttribute('viewBox',`0 0 ${CW} ${CH}`);
    bgsvg.style.cssText=`position:absolute;left:${-PADX}px;top:${-PADY}px;width:${CW}px;height:${CH}px;pointer-events:none;`;
    bgsvg.innerHTML=`<path data-wikigraph-layer="outlines" d="${lattice.outlinePath}" fill="none" stroke="#6E879329" stroke-width="0.9"/><path data-wikigraph-layer="triangle-spokes" d="${lattice.spokePath}" fill="none" stroke="#6E87931F" stroke-width="0.75"/>`;
    fieldInner.insertBefore(bgsvg, fieldInner.firstChild);
    const prewarm=()=>cachedLatticeForLens(key==='core'?'overview':'core',1820,1105,PADX,PADY);
    if('requestIdleCallback' in window) requestIdleCallback(prewarm,{timeout:800});
    else setTimeout(prewarm,0);
  }
  const camera=cameraHandoff
    ? cameraForLensSwitch(cameraHandoff.camera,sourceLens,key,cameraHandoff.focus)
    : initialCameraForLens(key);
  iScale=camera.scale; ix=camera.x; iy=camera.y; applyF();
  if(outgoingRoot){
    requestAnimationFrame(()=>{
      outgoingRoot.style.transition='opacity 100ms linear';
      outgoingRoot.style.opacity='0';
      setTimeout(()=>outgoingRoot.remove(),100);
    });
  }
  if(document.readyState==='complete') requestAnimationFrame(applyF);
  else addEventListener('load',applyF,{once:true});
  fit();
}

// ── 데이터 결속 (디자인은 불변, 텍스트·클릭·증식만) ─────────────────────
function setText(el, s){ if(!el) return; const t=el.matches('span,div,p')?el:el; t.textContent=s; }
function applyWikiGraphNaming(root,key){
  const viewName=viewNameForLens(key);
  const logo=root.querySelector('[data-pencil-name="logo"]');
  if(logo){
    logo.setAttribute('viewBox','0 0 20 20');
    logo.removeAttribute('data-icon-name');
    logo.removeAttribute('data-icon-set');
    logo.setAttribute('role','img');
    logo.setAttribute('aria-label','WikiGraph rooted hex logo');
    logo.innerHTML=`<path d="${WIKIGRAPH_LOGO_PATH}" fill="none" stroke="#26221A" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" vector-effect="non-scaling-stroke"/>`;
  }
  const wordmark=root.querySelector('[data-pencil-name="wordmark"]');
  if(wordmark){
    wordmark.textContent='WikiGraph';
    wordmark.setAttribute('aria-label',`WikiGraph ${viewName}`);
    const label=document.createElement('span');
    label.setAttribute('data-pencil-name','view-name');
    label.textContent=viewName;
    label.style.cssText="margin-left:8px;color:#1783FF;font:600 10px/1 'Inter',system-ui,sans-serif;letter-spacing:.25px;vertical-align:middle;";
    wordmark.appendChild(label);
  }
  root.querySelectorAll('[data-pencil-name="s"]').forEach(row=>{
    const statKey=row.querySelector('[data-pencil-name="sk"]');
    if(statKey&&statKey.textContent.trim()==='layout'){
      const statValue=row.querySelector('[data-pencil-name="sv"]');
      if(statValue) statValue.textContent=viewName;
    }
  });
  document.title=`WikiGraph — ${viewName}`;
}
function bind(root, key, parts){
  applyWikiGraphNaming(root,key);
  // 공통: stats 결속 (sk=키, sv=값 쌍 순서 준수)
  const svs=allName(root,'="sv"'), sks=allName(root,'="sk"');
  const stat={"notes":D.totals.notes, "modules":D.totals.modules};
  sks.forEach((k,i)=>{ const kk=k.textContent.trim(); if(stat[kk]!=null&&svs[i]) svs[i].textContent=stat[kk]; });
  // 공통: 대륙 알약·폴더 타일 → 렌즈 라우팅
  for(const comm of ["core","adapters"]){
    const pill=byName(root,'continent-pill:'+comm);
    const lbl=byName(root,'continent-pill-label:'+comm);
    if(!pill) continue;
    // 위치: 대륙 타일들의 실측 중앙 x (높이는 디자인 유지) — 미저장 유실된 개선판 복원 (유저 지시)
    const modNames=new Set((D.communities[comm]||[]).map(m=>m.name));
    const xs=allName(root,'^="folder:"').map(e=>{
      const segs=e.getAttribute('data-pencil-name').split(':');
      if(segs.length!==2||!modNames.has(segs[1])) return null;
      const m=(e.getAttribute('class')||'').match(/left-\[(-?[\d.]+)px\]/); return m?parseFloat(m[1])+78:null;
    }).filter(v=>v!=null);
    if(xs.length){ pill.style.left=((Math.min(...xs)+Math.max(...xs))/2)+'px'; pill.style.transform='translateX(-50%)'; }
    // 스타일: merge 단추와 동일 (흰 바탕·하늘색 테두리·검정 글자)
    pill.style.cssText+=';background:#FFFFFF;border:1.2px solid #1783FF;height:24px;width:auto;padding:0 12px;display:flex;align-items:center;justify-content:center;border-radius:12px;';
    pill.textContent=comm;
    pill.style.color='#26221A'; pill.style.font="700 15px 'Roboto Mono',monospace"; pill.style.lineHeight='1';
    if(lbl) lbl.remove();
    pill.dataset.hxLink=1; pill.addEventListener('click',()=>route('#/'+comm));
  }
  // 라벨·점은 포인터 투과 — 호버·클릭은 육각 본체(folder/preview)로만 (호버 깜빡임 방지)
  for(const pfx of ['label:','dot:']){
    allName(root,'^="'+pfx+'"').forEach(el=>{ el.style.pointerEvents='none'; });
  }
  for(const pfx of ['folder:','preview:']){
  allName(root,'^="'+pfx+'"').forEach(el=>{
    const segs=el.getAttribute('data-pencil-name').split(':');
    el.dataset.hxLink=1;
    if(segs.length===2){ // 모듈 타일 → 해당 모듈 board 렌즈
      const mod=segs[1];
      const comm=(D.communities.adapters||[]).some(m=>m.name===mod)?'adapters':'core';
      el.addEventListener('click',()=>route('#/'+comm+'/'+mod));
    } else { // 노트 타일 → 노트 페이지 (slug의 -/_ 관용 허용)
      const n=D.notes.find(x=>x.mod===segs[1]&&x.slug.replace(/-/g,'_')===segs[2].replace(/-/g,'_'));
      if(n) el.addEventListener('click',()=>location.href=n.url);
    }
  });}
  // vocab-link 칩·범례 → Vocabulary 노트
  allName(root,'^="lg-"').forEach(el=>{ el.dataset.hxLink=1;
    const t=el.getAttribute('data-pencil-name').replace(/^lg-(ev|type):/,'');
    if(t!==el.getAttribute('data-pencil-name'))
      el.addEventListener('click',()=>location.href='/Vocabulary/graph/'+(t==='supersedes'?'supersede':t));
  });
  allName(root,'^="tree-vocab:"').forEach(el=>{ el.dataset.hxLink=1;
    const v=el.getAttribute('data-pencil-name').split(':')[1];
    if(!['groups','more'].includes(v)) el.addEventListener('click',()=>location.href='/Vocabulary/graph/'+v);
  });
  // path-bar 결속 (디자인의 c1=루트, c2=하위 경로)
  const c1=byName(root,'c1'), c2=byName(root,'c2');
  if(c1) c1.textContent='openarms';
  if(c2) c2.textContent=(parts&&parts.length?' / '+parts.join(' / '):'');
  // 디자인의 줌 컨트롤 배선 (+ / − / ⛶=전체 조망)
  // TYPED EDGES 범례 카드·교차 엣지 데모(선+칩) 제거 (유저 지시 2026-07-16)
  const tl=byName(root,'legend:typed-edges'); if(tl) tl.remove();
  allName(root,'^="xedge"').forEach(el=>el.remove());
  // 사건 단추 전부: 흰 바탕·검정 글자·merge 크기(24px/15px)·정중앙 (유저 지시)
  // 좌표 = 관계 카드쌍의 정확한 중점 (선 위 정중앙, 선은 양옆으로 이어져 보임)
  // 단추 = 선 중점 정중앙 (선은 양옆으로 관통해 보인다)
  // revise는 선이 짧아(카드 간극 54px) 단추가 선을 삼킴 — 선 위로 올린다. 긴 선은 중점 유지.
  const CHIP_POS={supersede:[933,193],split:[1048,543],derive:[1423,294],revise:[1163,677],retire:[1553,606],reclassify:[1553,726]};
  allName(root,'^="lineage-event-button:"').forEach(el=>{
    el.style.cssText+=';background:#FFFFFF;border:1.2px solid #1783FF;height:24px;width:auto;padding:0 10px;display:flex;align-items:center;justify-content:center;';
    el.querySelectorAll('div,span').forEach(lb=>{
      lb.style.cssText+=';color:#26221A;font-size:15px;width:auto;height:auto;line-height:1;display:block;transform:translateY(-1px);';
    });
    const nm=el.getAttribute('data-pencil-name').split(':')[1];
    if(CHIP_POS[nm]){ const [cx,cy]=CHIP_POS[nm];
      el.style.left=cx+'px'; el.style.top=cy+'px'; el.style.transform='translate(-50%,-50%)'; }
  });
  for(const pfx of ['lg-ev:','lg-type:']){
    allName(root,'^="'+pfx+'"').forEach(el=>{
      el.style.cssText+=';background:#FFFFFF;border:1px solid #1783FF;';
      el.querySelectorAll('div,span').forEach(lb=>{ lb.style.color='#26221A'; });
    });
  }
  const fieldCenter=()=>{ const fr=fieldEl.getBoundingClientRect(); return [fr.x+fr.width/2, fr.y+fr.height/2]; };
  const zp=byName(root,'plus'), zm=byName(root,'minus'), zf=byName(root,'fs');
  if(zp){ zp.dataset.hxLink=1; zp.addEventListener('click',()=>zoomAt(1.25, ...fieldCenter())); }
  if(zm){ zm.dataset.hxLink=1; zm.addEventListener('click',()=>zoomAt(1/1.25, ...fieldCenter(),120)); }
  if(zf){ zf.dataset.hxLink=1; zf.addEventListener('click',()=>{ iScale=1; ix=0; iy=0; applyF(); }); }
  if(key==='board'||key==='ledger') bindBoard(root, parts);
  // footer 우측에 sync 시각
  const foot=byName(root,'footer'); if(foot){ const s=document.createElement('span');
    s.style.cssText='position:absolute;right:26px;bottom:18px;font:12.5px Roboto Mono;color:#8A8578';
    s.textContent='content sync '+D.generated; foot.appendChild(s); }
}

function bindBoard(root, parts){
  const comm=parts[0]||'core', mod=parts[1]||'board';
  const ns=D.notes.filter(n=>n.comm===comm&&n.mod===mod)
    .sort((a,b)=>((a.created||'')+a.slug).localeCompare((b.created||'')+b.slug));
  // 디자인의 lineage-node:<slug> 카드에 라이브 노트 결속; 못 찾으면 클릭만 살림
  const seen=new Set();
  const norm=s=>String(s).toLowerCase().replace(/[-_\s]/g,'');
  allName(root,'^="lineage-node:"').forEach(el=>{
    const slug=el.getAttribute('data-pencil-name').split(':')[1];
    const b=norm(slug);
    const n=ns.find(x=>{const a=norm(x.slug); return a===b||a.startsWith(b)||b.startsWith(a);})
          ||D.notes.find(x=>norm(x.slug)===b);
    el.dataset.hxLink=1;
    if(n){ seen.add(n.slug); el.addEventListener('click',()=>openLedger(root,n)); }
  });
  // 디자인에 없는 신규 노트 = 카드 복제 append (A2: 기존 좌표 불변, 자기 날짜 열의 빈 슬롯에)
  const field=byName(root,'lineage-ledger-field');
  const proto=byName(root,'lineage-node:card-lane-evidence')||allName(root,'^="lineage-node:"')[0];
  if(field&&proto){
    // 좌표는 레이아웃이 아니라 마크업(left-[Npx] 클래스)에서 직접 읽는다 — Tailwind CDN 컴파일 경합 무관
    const cls=(el,axis)=>{const m=(el.getAttribute('class')||'').match(new RegExp(axis+'-\\[(-?[\\d.]+)px\\]')); return m?parseFloat(m[1]):null;};
    const px=el=>parseFloat(el.style.left)||cls(el,'left')||0;
    const py=el=>parseFloat(el.style.top)||cls(el,'top')||0;
    // 열 중심 = 날짜 라벨의 중심. 카드 left = 열 중심 - 103 (카드 206 중심 정렬)
    const centers={};
    allName(root,'^="lineage:date:"').forEach(el=>{
      const d=el.getAttribute('data-pencil-name').split(':')[2];
      centers[d]=px(el)+(cls(el,'w')||109)/2;
    });
    const colKeys=Object.keys(centers).sort();
    const cols={}; colKeys.forEach(d=>cols[d]=centers[d]-103);
    const occupancy={};
    const colLefts={};
    allName(root,'^="lineage-node:"').forEach(el=>{
      const cx=px(el)+103; let best=null;
      for(const d of colKeys){ if(Math.abs(centers[d]-cx)<200 && (best===null||Math.abs(centers[d]-cx)<Math.abs(centers[best]-cx))) best=d; }
      if(best!=null){
        occupancy[best]=Math.max(occupancy[best]||0, py(el));
        (colLefts[best]=colLefts[best]||[]).push(px(el));
      }
    });
    // 열의 카드 left 기준 = 그 열 디자인 카드들의 최빈 left (라벨 중심과의 편차 제거)
    colKeys.forEach(d=>{ const ls=colLefts[d]; if(ls&&ls.length){
      const freq={}; let best=ls[0];
      ls.forEach(v=>{ freq[v]=(freq[v]||0)+1; if(freq[v]>freq[best]||(freq[v]===freq[best]&&v<best)) best=v; });
      cols[d]=best;
    }});
    ns.filter(n=>!seen.has(n.slug)).forEach(n=>{
      const key=(n.created||'').slice(5).replace('-','.');
      const d=cols[key]!=null?key:colKeys[colKeys.length-1];
      if(d==null) return;
      const top=(occupancy[d]||73)+90;
      if(top>1005) return; // 필드 바닥 초과만 제외 (트리에서 접근 가능)
      occupancy[d]=top;
      const c=proto.cloneNode(true);
      c.setAttribute('data-pencil-name','lineage-node:'+n.slug);
      c.style.left=cols[d]+'px'; c.style.top=top+'px';
      c.querySelectorAll('div,span').forEach(e=>{ e.style.whiteSpace='nowrap'; });
      const t=[...c.querySelectorAll('div,span')].find(e=>e.children.length===0&&e.textContent.trim());
      if(t){ t.textContent=n.title.slice(0,14); t.style.width='auto'; }
      c.dataset.hxLink=1; c.addEventListener('click',()=>openLedger(root,n));
      field.appendChild(c);
    });
  }
}

// 확장 원장: ledger 프레임의 anchors에 실데이터 결속 (빈 필드=디자인의 미연결 유지)
function openLedger(root, n){
  if(lensKey!=='ledger'){ route('#/'+n.comm+'/'+n.mod+'/!'+n.slug); return; }
  const set=(name,val,keep)=>{ const el=byName(stage,name); if(!el) return;
    if(val) el.textContent=val; else if(!keep) return; };
  set('expanded-ledger:title', n.title);
  set('expanded-ledger:wikinote-description', 'description · '+(n.summary||'미연결'));
  set('expanded-ledger:wikinote-type', 'type · '+(n.type||'미연결'));
  set('expanded-ledger:wikinote-tags', 'tags · '+(n.tags.join(', ')||'미연결'));
  set('expanded-ledger:wikinote-note-path', 'note_path · '+n.path);
  set('expanded-ledger:lineage-event', n.supersedes.length?'event · supersede':'event · 미연결');
  set('expanded-ledger:lineage-predecessor-1', n.supersedes[0]?('← '+n.supersedes[0]):'');
  set('expanded-ledger:lineage-predecessor-2', n.supersedes[1]?('← '+n.supersedes[1]):'');
  set('expanded-ledger:time-from', 'valid_from · '+(n.created||'미연결'));
  set('expanded-ledger:time-to', 'valid_to · '+(n.status==='current'?'current':(n.status||'미연결')));
  set('expanded-ledger:time-recorded', 'recorded_at · '+(n.updated||'미연결'));
  set('expanded-ledger:trace-node-id', n.node_id?('node_id · '+n.node_id+' r'+(n.revision||'1')):'node_id · 신규 발급');
  set('expanded-ledger:trace-sources', 'sources · '+(n.sources.join('; ')||'미연결'));
  const ob=byName(stage,'expanded-ledger:open-note');
  if(ob){ ob.dataset.hxLink=1; ob.onclick=()=>location.href=n.url; }
  const cl=byName(stage,'expanded-ledger:close');
  if(cl){ cl.dataset.hxLink=1; cl.onclick=()=>route('#/'+n.comm+'/'+n.mod); }
}

// ── 라우터 + 시맨틱 줌 ────────────────────────────────────────────────────
function route(h){ if(location.hash!==h) location.hash=h; else onRoute(); }
function onRoute(){
  const parts=location.hash.replace(/^#\/?/,'').split('/').filter(Boolean);
  if(parts.length===0) mount('overview',[]);
  else if(parts.length===1) mount(parts[0]==='adapters'?'adapters':'core',[parts[0]]);
  else if(parts[2]&&parts[2].startsWith('!')){ mount('ledger',[parts[0],parts[1]]);
    const n=window.__notes[parts[0]+'/'+parts[1]+'/'+parts[2].slice(1)];
    if(n) openLedger(stage,n); }
  else mount('board',[parts[0],parts[1]]);
}
addEventListener('hashchange', onRoute);

let lastSwitch=0;
let fieldEl=null, fieldInner=null, iScale=1, ix=0, iy=0;
const PADX=1820*0.3, PADY=1105*0.3; // 캔버스 사방 30% 여유 (유저 지시)
// CAMERA_MODEL_START
const CAMERA_WIDTH=1820, CAMERA_HEIGHT=1105, CAMERA_MIN_SCALE=0.6;
const HEX_VIEW_MIN_SCALE=0.7, HEX_VIEW_MAX_SCALE=2.6, EVOLUTION_VIEW_MAX_SCALE=4;
const WHEEL_FRAME_DELTA=120, WHEEL_ZOOM_MULTIPLIER=3, CAMERA_NON_STRICT_MARGIN_RATIO=0.12;
function scaleBoundsForLens(key){
  return (key==='board'||key==='ledger')
    ? {min:CAMERA_MIN_SCALE,max:EVOLUTION_VIEW_MAX_SCALE}
    : {min:HEX_VIEW_MIN_SCALE,max:HEX_VIEW_MAX_SCALE};
}
function clampScaleForLens(key,scale){
  const bounds=scaleBoundsForLens(key);
  return Math.min(bounds.max,Math.max(bounds.min,scale));
}
function clampCameraAxis(value,min,max){
  return min>max?(min+max)/2:Math.min(max,Math.max(min,value));
}
function clampCamera(scale,x,y,marginRatio=0){
  const minX=CAMERA_WIDTH-scale*(CAMERA_WIDTH+CAMERA_WIDTH*(0.3+marginRatio));
  const maxX=scale*(CAMERA_WIDTH*(0.3+marginRatio));
  const minY=CAMERA_HEIGHT-scale*(CAMERA_HEIGHT+CAMERA_HEIGHT*(0.3+marginRatio));
  const maxY=scale*(CAMERA_HEIGHT*(0.3+marginRatio));
  return {scale,x:clampCameraAxis(x,minX,maxX),y:clampCameraAxis(y,minY,maxY)};
}
function cameraStep(scale,x,y,nextScale,pointerX,pointerY,minScale=CAMERA_MIN_SCALE){
  const pointerTargetX=pointerX-(pointerX-x)*nextScale/scale;
  const pointerTargetY=pointerY-(pointerY-y)*nextScale/scale;
  return clampCamera(nextScale,pointerTargetX,pointerTargetY,CAMERA_NON_STRICT_MARGIN_RATIO);
}
function wheelFactor(deltaY){
  if(!deltaY) return 1;
  const normalized=Math.min(120,Math.max(-120,deltaY));
  return Math.exp(-normalized*Math.log(1.1)*WHEEL_ZOOM_MULTIPLIER/120);
}
function takeWheelDelta(deltaY){
  return Math.min(WHEEL_FRAME_DELTA,Math.max(-WHEEL_FRAME_DELTA,deltaY));
}
function shouldExitFloor(scale,minScale,deltaY){
  return scale<=minScale+1e-6 && deltaY>0;
}
function initialCameraForLens(key){
  const scale=(key==='board'||key==='ledger')?0.8:1;
  return clampCamera(scale,CAMERA_WIDTH*(1-scale)/2,CAMERA_HEIGHT*(1-scale)/2);
}
function isHexViewLens(key){
  return key==='overview'||key==='core'||key==='adapters';
}
function cameraForLensSwitch(camera,sourceLens,targetLens,focus=null){
  if((sourceLens==='core'||sourceLens==='adapters')&&targetLens==='overview'){
    return cameraStep(
      camera.scale,
      camera.x,
      camera.y,
      1,
      CAMERA_WIDTH/2,
      CAMERA_HEIGHT/2,
      HEX_VIEW_MIN_SCALE,
    );
  }
  if(sourceLens==='overview'&&(targetLens==='core'||targetLens==='adapters')){
    if(!focus) return initialCameraForLens(targetLens);
    const entryScale=1;
    const worldX=(focus.x-camera.x)/camera.scale;
    const worldY=(focus.y-camera.y)/camera.scale;
    return clampCamera(
      entryScale,
      focus.x-worldX*entryScale,
      focus.y-worldY*entryScale,
      CAMERA_NON_STRICT_MARGIN_RATIO,
    );
  }
  if(isHexViewLens(sourceLens)&&isHexViewLens(targetLens)){
    return {scale:camera.scale,x:camera.x,y:camera.y};
  }
  return initialCameraForLens(targetLens);
}
function viewNameForLens(key){
  return (key==='board'||key==='ledger')?'Evolution View':'Hex View';
}
// CAMERA_MODEL_END
function applyF(){
  // 팬 경계: 확장 캔버스(-PAD ~ 1820+PAD) 밖은 못 본다 — 배율 1에서도 ±30% 드래그 가능
  if(fieldInner) fieldInner.style.transform=`translate(${ix}px,${iy}px) scale(${iScale})`;
  const zt=stage.querySelector('[data-pencil-name="zt"]');
  if(zt) zt.textContent=iScale.toFixed(1)+'x';
  // 미니맵 뷰포트: 축소판이 그리는 본 필드(1820×1105) 좌표계 기준 + 박스 클램프
  // → 최소 배율(전체 보기)에선 정확히 풀 박스
  const vp=stage.querySelector('[data-pencil-name="viewport"]');
  if(vp){
    // 박스는 반드시 미니맵의 자식·border-box — 부모가 달라 프레임 좌표로 그려지며 이탈하던 결함 봉인
    const mm=stage.querySelector('[data-pencil-name="minimap"],[data-pencil-name="lineage-ledger-minimap"]');
    if(mm&&vp.parentElement!==mm){ mm.appendChild(vp); vp.style.position='absolute'; }
    vp.style.boxSizing='border-box'; vp.style.margin='0'; vp.style.transform='none';
    const x0=Math.max(0, -ix/iScale), x1=Math.min(1820, (-ix+1820)/iScale);
    const y0=Math.max(0, -iy/iScale), y1=Math.min(1105, (-iy+1105)/iScale);
    const mapW=mm.clientWidth, mapH=mm.clientHeight;
    vp.style.left=(x0/1820*mapW).toFixed(1)+'px'; vp.style.top=(y0/1105*mapH).toFixed(1)+'px';
    vp.style.width=((x1-x0)/1820*mapW).toFixed(1)+'px'; vp.style.height=((y1-y0)/1105*mapH).toFixed(1)+'px';
  }
}
function zoomAt(k, px, py, zoomOutIntent=0){
  if(!fieldEl) return;
  const fr=fieldEl.getBoundingClientRect();
  const u=fr.width/1820; // 화면px -> 필드css px 환산비 (스테이지 배율 포함)
  const lx=Math.min(1820, Math.max(0,(px-fr.x)/u));
  const ly=Math.min(1105, Math.max(0,(py-fr.y)/u));
  const bounds=scaleBoundsForLens(lensKey);
  const exitFloor=shouldExitFloor(iScale,bounds.min,zoomOutIntent);
  const ns=clampScaleForLens(lensKey,iScale*k);
  const next=cameraStep(iScale,ix,iy,ns,lx,ly,bounds.min);
  iScale=next.scale; ix=next.x; iy=next.y; applyF();
  if(ns<=bounds.min+1e-6 && k<1){
    if(exitFloor && Date.now()-lastSwitch>700){
      lastSwitch=Date.now();
      if(lensKey==='board'||lensKey==='ledger'){
        route('#/'+lensParts[0]);
      } else if(lensKey!=='overview'){
        if(wheelFrame){ cancelAnimationFrame(wheelFrame); wheelFrame=0; }
        wheelDelta=0;
        pendingCamera={sourceLens:lensKey,camera:{scale:iScale,x:ix,y:iy}};
        route('#/');
      }
    }
    return;
  }
  semantic(px,py);
}
let wheelFrame=0, wheelDelta=0, wheelX=0, wheelY=0;
function flushWheel(){
  wheelFrame=0;
  const delta=takeWheelDelta(wheelDelta);
  wheelDelta-=delta;
  zoomAt(wheelFactor(delta),wheelX,wheelY,Math.max(0,delta));
  if(Math.abs(wheelDelta)>0.01) wheelFrame=requestAnimationFrame(flushWheel);
}
wrap.addEventListener('wheel', e=>{
  e.preventDefault();
  const unit=e.deltaMode===1?16:e.deltaMode===2?innerHeight:1;
  wheelDelta+=e.deltaY*unit; wheelX=e.clientX; wheelY=e.clientY;
  if(!wheelFrame) wheelFrame=requestAnimationFrame(flushWheel);
},{passive:false});
function semantic(px,py){
  if(Date.now()-lastSwitch<700) return;
  if(iScale<scaleBoundsForLens(lensKey).max-1e-6) return;
  // 커서 아래 실제 디자인 타일로 목적지 판정 (화면중앙·사각형 어림 금지)
  const X=px??innerWidth/2, Y=py??innerHeight/2;
  const fr=fieldEl.getBoundingClientRect();
  const unit=fr.width/CAMERA_WIDTH;
  const focus={
    x:Math.min(CAMERA_WIDTH,Math.max(0,(X-fr.x)/unit)),
    y:Math.min(CAMERA_HEIGHT,Math.max(0,(Y-fr.y)/unit)),
  };
  const el=document.elementFromPoint(X,Y);
  const TILE_SEL='[data-pencil-name^="folder:"],[data-pencil-name^="preview:"],[data-pencil-name^="label:"],[data-pencil-name^="dot:"]';
  const tile=el&&el.closest&&el.closest(TILE_SEL);
  const modOf=t=>t.getAttribute('data-pencil-name').split(':')[1];
  if(lensKey==='overview'){
    let comm=null;
    if(tile){ const mod=modOf(tile);
      comm=(D.communities.adapters||[]).some(m=>m.name===mod)?'adapters':'core'; }
    else { const fx=(X-tx)/scale, fy=(Y-ty)/scale; // 바다 위면 프레임 좌표로
      comm=(fx>1100&&fy>690)?'adapters':'core'; }
    if(wheelFrame){ cancelAnimationFrame(wheelFrame); wheelFrame=0; }
    wheelDelta=0;
    pendingCamera={sourceLens:lensKey,camera:{scale:iScale,x:ix,y:iy},focus};
    lastSwitch=Date.now(); route('#/'+comm);
  } else if(lensKey==='core'||lensKey==='adapters'){
    if(!tile) return; // 타일 밖 확대는 렌즈 전환하지 않는다
    if(wheelFrame){ cancelAnimationFrame(wheelFrame); wheelFrame=0; }
    wheelDelta=0;
    pendingCamera={sourceLens:lensKey,camera:{scale:iScale,x:ix,y:iy},focus};
    lastSwitch=Date.now(); route('#/'+lensKey+'/'+modOf(tile));
  }
}
// 드래그·클릭 공존: 어디서든 팬 시작 가능, 6px 미만 이동은 클릭으로 판정
let drag=null, dragMoved=0;
wrap.addEventListener('mousedown',e=>{ drag=[e.clientX,e.clientY]; dragMoved=0; });
addEventListener('mouseup',()=>drag=null);
addEventListener('mousemove',e=>{ if(!drag||!fieldEl) return;
  const dx=e.clientX-drag[0], dy=e.clientY-drag[1];
  dragMoved+=Math.abs(dx)+Math.abs(dy);
  const u=fieldEl.getBoundingClientRect().width/1820;
  const bounded=clampCamera(iScale,ix+dx/u,iy+dy/u,CAMERA_NON_STRICT_MARGIN_RATIO);
  ix=bounded.x; iy=bounded.y;
  drag=[e.clientX,e.clientY]; applyF(); });
wrap.addEventListener('click',e=>{ if(dragMoved>6){ e.stopPropagation(); e.preventDefault(); } }, true);

onRoute();
</script></body></html>
"""

if __name__ == "__main__":
    build()
