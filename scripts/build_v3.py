#!/usr/bin/env python3
"""Rebuild standalone HTML with Chinese descriptions"""
import json

with open('theory_relationship_db.json', 'r', encoding='utf-8') as f:
    db_json = f.read()

html = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>管理学理论图谱 - MISQ/ISR/JMIS/JAIS (2015-2025)</title>
<style>
* { margin:0; padding:0; box-sizing:border-box; }
body { font-family: -apple-system,BlinkMacSystemFont,'Segoe UI','Microsoft YaHei',sans-serif; background:linear-gradient(135deg,#0f172a,#1e293b); color:#e2e8f0; min-height:100vh; }
.hdr { text-align:center; padding:24px 20px 18px; border-bottom:1px solid rgba(255,255,255,0.06); }
.hdr h1 { font-size:2rem; background:linear-gradient(90deg,#60a5fa,#a78bfa,#f472b6); -webkit-background-clip:text; -webkit-text-fill-color:transparent; background-clip:text; }
.hdr .sub { color:#64748b; font-size:.9rem; margin-top:4px; }
.stats { display:flex; justify-content:center; gap:28px; margin-top:14px; flex-wrap:wrap; }
.stats .i { text-align:center; }
.stats .v { font-size:1.5rem; font-weight:700; color:#60a5fa; }
.stats .l { font-size:.75rem; color:#475569; }
.grid { display:grid; grid-template-columns:280px 1fr 340px; gap:14px; padding:14px; max-width:1500px; margin:0 auto; min-height:80vh; }
.pnl { background:rgba(30,41,59,.7); border-radius:12px; padding:14px; border:1px solid rgba(255,255,255,.06); }
.pnl h2 { font-size:.95rem; font-weight:600; color:#f1f5f9; margin-bottom:10px; padding-bottom:8px; border-bottom:1px solid rgba(255,255,255,.06); }
.sbox { width:100%; padding:7px 11px; border-radius:7px; border:1px solid rgba(255,255,255,.1); background:rgba(15,23,42,.6); color:#e2e8f0; font-size:.88rem; margin-bottom:8px; outline:none; }
.sbox:focus { border-color:#60a5fa; }
.sbox::placeholder { color:#475569; }
.vl { max-height:66vh; overflow-y:auto; }
.vi { padding:7px 9px; margin:2px 0; border-radius:7px; cursor:pointer; display:flex; justify-content:space-between; align-items:center; transition:background .12s; font-size:.85rem; }
.vi:hover { background:rgba(96,165,250,.12); }
.vi.on { background:rgba(96,165,250,.22); border-left:3px solid #60a5fa; }
.vi .c { background:rgba(96,165,250,.18); color:#93c5fd; padding:1px 6px; border-radius:8px; font-size:.72rem; }
.vi .zh { font-size:.75rem; color:#64748b; margin-top:2px; }
.empty { text-align:center; padding:40px 16px; color:#475569; }
.empty .ic { font-size:2.2rem; margin-bottom:8px; }
.det h3 { margin-bottom:10px; }
.sec { margin-bottom:14px; }
.st { font-size:.82rem; font-weight:600; color:#94a3b8; margin-bottom:6px; }
.tc { background:rgba(96,165,250,.07); border-radius:9px; padding:10px; margin-bottom:6px; border-left:3px solid #60a5fa; cursor:pointer; transition:background .12s; }
.tc:hover { background:rgba(96,165,250,.14); }
.tc h4 { color:#f1f5f9; font-size:.88rem; margin-bottom:2px; }
.tc .m { font-size:.78rem; color:#64748b; }
.tc .zh { font-size:.78rem; color:#94a3b8; margin-top:3px; font-style:italic; }
.mi { padding:6px 9px; margin:2px 0; border-radius:7px; font-size:.82rem; }
.mi.md { background:rgba(52,211,153,.07); border-left:3px solid #34d399; }
.mi.mo { background:rgba(251,146,60,.07); border-left:3px solid #fb923c; }
.bdg { display:inline-block; padding:1px 6px; border-radius:7px; font-size:.68rem; font-weight:500; margin-right:3px; }
.bdg.md { background:rgba(52,211,153,.18); color:#34d399; }
.bdg.mo { background:rgba(251,146,60,.18); color:#fb923c; }
.bdg.th { background:rgba(96,165,250,.18); color:#93c5fd; }
.tags { display:flex; flex-wrap:wrap; gap:4px; }
.tags .bdg { cursor:pointer; }
.tags .bdg:hover { filter:brightness(1.3); }
.nw { position:relative; height:520px; overflow:hidden; background:rgba(15,23,42,.35); border-radius:9px; }
.nw svg { width:100%; height:100%; }
.nn { cursor:pointer; }
.nn:hover { opacity:.8; }
.nn circle { transition:stroke-width .12s,stroke .12s; }
.nn.hl circle { stroke-width:4; stroke:#fbbf24 !important; }
.nl { stroke:rgba(96,165,250,.18); }
.tip { position:fixed; background:rgba(15,23,42,.95); border:1px solid rgba(255,255,255,.12); border-radius:7px; padding:7px 11px; font-size:.8rem; pointer-events:none; z-index:999; opacity:0; transition:opacity .12s; max-width:300px; }
::-webkit-scrollbar { width:5px; }
::-webkit-scrollbar-thumb { background:rgba(100,116,139,.35); border-radius:3px; }
@media(max-width:1100px){ .grid{grid-template-columns:1fr;} .nw{height:380px;} }
</style>
</head>
<body>
<div class="hdr">
<h1>📊 管理学理论图谱</h1>
<div class="sub">MISQ · ISR · JMIS · JAIS ｜ 2015–2025 ｜ 800篇论文 · 22个理论 · 43个变量</div>
<div class="stats">
<div class="i"><div class="v">800</div><div class="l">论文</div></div>
<div class="i"><div class="v" id="st">0</div><div class="l">理论</div></div>
<div class="i"><div class="v" id="sv">0</div><div class="l">变量</div></div>
<div class="i"><div class="v">4</div><div class="l">顶刊</div></div>
</div>
</div>
<div class="grid">
<div class="pnl">
<h2>🔍 核心变量（点击查看详情）</h2>
<input class="sbox" id="sb" placeholder="搜索变量（中英文）…">
<div class="vl" id="vl"></div>
</div>
<div class="pnl">
<h2>🕸️ 理论–变量关系网络</h2>
<div class="nw" id="net"></div>
</div>
<div class="pnl">
<h2>📋 详情面板</h2>
<div id="det"><div class="empty"><div class="ic">👆</div>点击左侧变量或图中节点<br>查看理论、中介、调节关系</div></div>
</div>
</div>
<div class="tip" id="tip"></div>
<script>
const D=''' + db_json + ''';
const T=D.theories,V=D.variables;
const cap=s=>s.charAt(0).toUpperCase()+s.slice(1);
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&#39;');
document.getElementById('st').textContent=Object.keys(T).length;
document.getElementById('sv').textContent=Object.keys(V).length;

function rvl(f){
  const el=document.getElementById('vl');
  const items=Object.entries(V).sort((a,b)=>b[1].paper_count-a[1].paper_count);
  el.innerHTML=items.filter(([n,d])=>{
    if(!f)return true;
    const zh=(d.zh_description||'').toLowerCase();
    return n.toLowerCase().includes(f)||zh.includes(f);
  }).map(([n,d])=>{
    const zh=d.zh_description?'<div class="zh">'+esc(d.zh_description.split(' - ')[0])+'</div>':'';
    return '<div class="vi" data-v="'+esc(n)+'" onclick="selV(\\''+esc(n).replace(/\\'/g,"\\\\'")+'\\')"><div><span>'+esc(cap(n))+'</span>'+zh+'</div><span class="c">'+d.paper_count+'</span></div>';
  }).join('');
}
rvl();
document.getElementById('sb').addEventListener('input',e=>rvl(e.target.value.toLowerCase()));

function selV(name){
  document.querySelectorAll('.vi').forEach(el=>el.classList.toggle('on',el.dataset.v===name));
  const vd=V[name];if(!vd)return;
  const ths=vd.theories||[],meds=[],mods=[];
  ths.forEach(t=>{const td=T[t];if(td){if(td.mediation_papers)meds.push(t);if(td.moderation_papers)mods.push(t);}});
  let h='<div class="det"><h3 style="color:#34d399">📊 '+esc(cap(name))+'</h3>';
  if(vd.zh_description)h+='<p style="color:#94a3b8;font-size:.85rem;margin-bottom:8px;font-style:italic">'+esc(vd.zh_description)+'</p>';
  h+='<p style="color:#64748b;margin-bottom:10px">论文数: <b>'+vd.paper_count+'</b></p>';
  h+='<div class="sec"><div class="st">🔗 相关理论（点击跳转）</div>';
  ths.forEach(t=>{const td=T[t];const zh=td&&td.zh_description?'<div class="zh">'+esc(td.zh_description)+'</div>':'';
    h+='<div class="tc" onclick="selT(\\''+esc(t).replace(/\\'/g,"\\\\'")+'\\')"><h4>'+esc(t)+'</h4><div class="m">'+(td?td.paper_count:0)+' 篇论文</div>'+zh+'</div>';});
  h+='</div>';
  h+='<div class="sec"><div class="st">🔄 常见中介作用</div>';
  if(meds.length)meds.forEach(t=>{const td=T[t];h+='<div class="mi md"><span class="bdg md">中介</span> '+esc(t)+'<div style="font-size:.76rem;color:#64748b;margin-top:2px">'+(td?td.mediation_papers:0)+' 篇涉及中介效应</div></div>';});
  else h+='<p style="color:#475569;font-size:.82rem">暂无中介角色记录</p>';
  h+='</div><div class="sec"><div class="st">⚡ 常见调节作用</div>';
  if(mods.length)mods.forEach(t=>{const td=T[t];h+='<div class="mi mo"><span class="bdg mo">调节</span> '+esc(t)+'<div style="font-size:.76rem;color:#64748b;margin-top:2px">'+(td?td.moderation_papers:0)+' 篇涉及调节效应</div></div>';});
  else h+='<p style="color:#475569;font-size:.82rem">暂无调节角色记录</p>';
  h+='</div></div>';
  document.getElementById('det').innerHTML=h;
  if(window.hlNode)hlNode(name);
}

function selT(name){
  document.querySelectorAll('.vi').forEach(el=>el.classList.remove('on'));
  const td=T[name];if(!td)return;
  let h='<div class="det"><h3 style="color:#60a5fa">📚 '+esc(name)+'</h3>';
  if(td.zh_description)h+='<p style="color:#94a3b8;font-size:.85rem;margin-bottom:8px;font-style:italic">'+esc(td.zh_description)+'</p>';
  h+='<p style="color:#64748b;margin-bottom:4px">论文: <b>'+td.paper_count+'</b></p>';
  h+='<p style="color:#64748b;margin-bottom:10px">期刊: '+(td.journals||[]).join(', ')+'</p>';
  h+='<div class="sec"><div class="st">🎯 核心变量（理论定义）</div><div class="tags">';
  (td.core_variables||[]).forEach(v=>{h+='<span class="bdg th" onclick="selV(\\''+esc(v).replace(/\\'/g,"\\\\'")+'\\')">'+esc(v)+'</span>';});
  h+='</div></div>';
  h+='<div class="sec"><div class="st">📊 研究中高频出现变量</div>';
  (td.top_variables||[]).slice(0,8).forEach(([v,c])=>{
    const vd=V[v];const zh=vd&&vd.zh_description?vd.zh_description.split(' - ')[0]:'';
    h+='<div class="vi" onclick="selV(\\''+esc(v).replace(/\\'/g,"\\\\'")+'\\')"><div><span>'+esc(cap(v))+'</span>'+(zh?'<div class="zh">'+esc(zh)+'</div>':'')+'</div><span class="c">'+c+'</span></div>';});
  h+='</div>';
  h+='<div class="sec"><div class="mi md"><span class="bdg md">中介</span> 中介效应论文: '+(td.mediation_papers||0)+' 篇</div>';
  h+='<div class="mi mo"><span class="bdg mo">调节</span> 调节效应论文: '+(td.moderation_papers||0)+' 篇</div></div>';
  h+='</div>';
  document.getElementById('det').innerHTML=h;
  if(window.hlNode)hlNode(name);
}

// Simple force network
(function(){
  const c=document.getElementById('net'),W=c.clientWidth,H=c.clientHeight;
  const ns='http://www.w3.org/2000/svg';
  const svg=document.createElementNS(ns,'svg');svg.setAttribute('viewBox','0 0 '+W+' '+H);c.appendChild(svg);
  const nodes=[],nm={};
  Object.entries(T).forEach(([n,d])=>{const nd={id:n,type:'t',r:Math.sqrt(d.paper_count)*4+8,p:d.paper_count,x:W/2+(Math.random()-.5)*200,y:H/2+(Math.random()-.5)*200,vx:0,vy:0};nodes.push(nd);nm[n]=nd;});
  Object.entries(V).filter(([,d])=>d.paper_count>=3).forEach(([n,d])=>{const nd={id:n,type:'v',r:Math.sqrt(d.paper_count)*3+5,p:d.paper_count,x:W/2+(Math.random()-.5)*300,y:H/2+(Math.random()-.5)*300,vx:0,vy:0};nodes.push(nd);nm[n]=nd;});
  const links=[];
  Object.entries(T).forEach(([tn,td])=>{(td.top_variables||[]).forEach(([vn,c])=>{if(c>=2&&nm[vn])links.push({s:nm[tn],t:nm[vn],w:c});});});
  const gL=document.createElementNS(ns,'g'),gN=document.createElementNS(ns,'g');svg.appendChild(gL);svg.appendChild(gN);
  links.forEach(l=>{const line=document.createElementNS(ns,'line');line.setAttribute('class','nl');line.setAttribute('stroke-width',Math.sqrt(l.w));l.el=line;gL.appendChild(line);});
  const tip=document.getElementById('tip');
  nodes.forEach(n=>{
    const g=document.createElementNS(ns,'g');g.setAttribute('class','nn');
    const ci=document.createElementNS(ns,'circle');ci.setAttribute('r',n.r);ci.setAttribute('fill',n.type==='t'?'#6366f1':'#10b981');ci.setAttribute('stroke',n.type==='t'?'#818cf8':'#34d399');ci.setAttribute('stroke-width',2);g.appendChild(ci);
    const tx=document.createElementNS(ns,'text');tx.textContent=n.type==='t'?n.id.split('(')[0].trim():cap(n.id);tx.setAttribute('font-size',n.type==='t'?'9':'8');tx.setAttribute('fill','#cbd5e1');tx.setAttribute('text-anchor','middle');tx.setAttribute('dy',n.r+12);g.appendChild(tx);
    n.el=g;n.circ=ci;
    g.addEventListener('click',()=>{if(n.type==='v')selV(n.id);else selT(n.id);});
    g.addEventListener('mouseenter',e=>{
      const vd=V[n.id];const zh=vd&&vd.zh_description?vd.zh_description.split(' - ')[0]:'';
      tip.innerHTML='<b>'+esc(n.id)+'</b>'+(zh?'<br><span style="color:#94a3b8;font-size:.78rem">'+esc(zh)+'</span>':'')+'<br>'+(n.type==='t'?'理论':'变量')+' ｜ '+n.p+' 篇';
      tip.style.opacity=1;tip.style.left=(e.clientX+12)+'px';tip.style.top=(e.clientY-10)+'px';
    });
    g.addEventListener('mousemove',e=>{tip.style.left=(e.clientX+12)+'px';tip.style.top=(e.clientY-10)+'px';});
    g.addEventListener('mouseleave',()=>{tip.style.opacity=0;});
    gN.appendChild(g);
  });
  function sim(){
    for(let i=0;i<nodes.length;i++)for(let j=i+1;j<nodes.length;j++){let dx=nodes[j].x-nodes[i].x,dy=nodes[j].y-nodes[i].y,d2=dx*dx+dy*dy||1,f=600/d2,fx=dx*f,fy=dy*f;nodes[i].vx-=fx;nodes[i].vy-=fy;nodes[j].vx+=fx;nodes[j].vy+=fy;}
    links.forEach(l=>{let dx=l.t.x-l.s.x,dy=l.t.y-l.s.y,d=Math.sqrt(dx*dx+dy*dy)||1,f=(d-110)*.004,fx=dx/d*f,fy=dy/d*f;l.s.vx+=fx;l.s.vy+=fy;l.t.vx-=fx;l.t.vy-=fy;});
    nodes.forEach(n=>{n.vx+=(W/2-n.x)*.001;n.vy+=(H/2-n.y)*.001;n.vx*=.85;n.vy*=.85;n.x+=n.vx;n.y+=n.vy;n.x=Math.max(n.r,Math.min(W-n.r,n.x));n.y=Math.max(n.r,Math.min(H-n.r,n.y));});
    nodes.forEach(n=>{n.el.setAttribute('transform','translate('+n.x+','+n.y+')');});
    links.forEach(l=>{l.el.setAttribute('x1',l.s.x);l.el.setAttribute('y1',l.s.y);l.el.setAttribute('x2',l.t.x);l.el.setAttribute('y2',l.t.y);});
  }
  let fr=0;(function run(){sim();fr++;if(fr<250)requestAnimationFrame(run);})();
  let dn=null,ox=0,oy=0;
  svg.addEventListener('mousedown',e=>{const r=svg.getBoundingClientRect(),sx=W/r.width,sy=H/r.height,mx=(e.clientX-r.left)*sx,my=(e.clientY-r.top)*sy;for(const n of nodes)if(Math.hypot(n.x-mx,n.y-my)<n.r+4){dn=n;ox=n.x-mx;oy=n.y-my;fr=200;(function r2(){sim();if(dn)requestAnimationFrame(r2);})();break;}});
  svg.addEventListener('mousemove',e=>{if(!dn)return;const r=svg.getBoundingClientRect(),sx=W/r.width,sy=H/r.height;dn.x=(e.clientX-r.left)*sx+ox;dn.y=(e.clientY-r.top)*sy+oy;});
  svg.addEventListener('mouseup',()=>{dn=null;});
  window.hlNode=function(id){nodes.forEach(n=>n.el.classList.toggle('hl',n.id===id));};
})();
</script>
</body>
</html>'''

with open('standalone.html','w',encoding='utf-8') as f:
    f.write(html)

import shutil
shutil.copy('standalone.html',r'C:\Users\Administrator\.openclaw\canvas\documents\theory-db\index.html')
shutil.copy('standalone.html',r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\管理学理论图谱.html')
print(f'Done! {len(html)} bytes')
