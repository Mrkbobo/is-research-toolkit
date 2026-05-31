#!/usr/bin/env python3
"""Build Variable Universe visualization"""
import json

with open(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\variable_universe.json', 'r', encoding='utf-8') as f:
    vdb = json.load(f)

vars_data = vdb['variables']

# Build relationship edges
edges = []
var_names = list(vars_data.keys())
for vname, vdata in vars_data.items():
    for ant in vdata.get('antecedents', []):
        edges.append({'from': ant, 'to': vname, 'type': 'antecedent'})
    for con in vdata.get('consequences', []):
        edges.append({'from': vname, 'to': con, 'type': 'consequence'})

# Generate HTML
esc = lambda s: s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('"','&quot;').replace("'","&#39;")

cards_html = ''
for vname, vdata in vars_data.items():
    zh = vdata.get('name_zh', vname)
    en = vdata.get('name_en', vname)
    defs = vdata.get('definition_zh', vdata.get('definition',''))
    dims = vdata.get('dimensions', [])
    scales = vdata.get('scales', [])
    ants = vdata.get('antecedents', [])
    cons = vdata.get('consequences', [])
    meds = vdata.get('mediators', [])
    mods = vdata.get('moderators', [])
    refs = vdata.get('key_refs', [])
    trend = vdata.get('trend', 'stable')
    
    trend_badge = {'rising_fast':'🔥 爆发','rising':'📈 上升','stable':'➡️ 稳定','declining':'📉 下降'}.get(trend, '➡️ 稳定')
    trend_color = {'rising_fast':'#ef4444','rising':'#22c55e','stable':'#94a3b8','declining':'#f97316'}.get(trend, '#94a3b8')
    
    # Scale items text
    scale_text = ''
    for s in scales:
        scale_text += f'<div style="font-size:.8rem;color:#94a3b8;margin:2px 0">📎 {esc(s["name"])} ({s.get("items","?")} items) [{s.get("source","")}]</div>'
    
    # Reference text
    ref_text = ''
    for r in refs[:5]:
        ref_text += f'<div style="font-size:.75rem;color:#64748b;margin:2px 0">📖 {esc(r)}</div>'
    
    cards_html += f'''
    <div class="card" id="card-{esc(vname)}" data-name="{esc(vname)}" data-zh="{esc(zh)}">
      <div class="card-hdr">
        <h3 onclick="toggle('{esc(vname)}')" style="cursor:pointer">
          <span class="zh-name">{esc(zh)}</span>
          <span class="en-name">{esc(en)}</span>
          <span class="badge" style="background:{trend_color}22;color:{trend_color}">{trend_badge}</span>
        </h3>
        <div class="def">{esc(defs)}</div>
        <div class="dims">维度: {esc(", ".join(dims))}</div>
      </div>
      <div class="card-body" id="body-{esc(vname)}" style="display:none">
        <div class="sec"><div class="st">📐 经典量表</div>{scale_text}</div>
        <div class="sec"><div class="st">⬅️ 前因变量 ({len(ants)})</div>
          <div class="tags">{"".join(f'<span class="tag ant" onclick="jumpTo(\\'{esc(a)}\\')">{esc(a)}</span>' for a in ants)}</div>
        </div>
        <div class="sec"><div class="st">➡️ 后果变量 ({len(cons)})</div>
          <div class="tags">{"".join(f'<span class="tag con" onclick="jumpTo(\\'{esc(c)}\\')">{esc(c)}</span>' for c in cons)}</div>
        </div>
        {f'<div class="sec"><div class="st">🔄 中介变量 ({len(meds)})</div><div class="tags">{"".join(f"<span class=\\'tag med\\'>{esc(m)}</span>" for m in meds)}</div></div>' if meds else ''}
        {f'<div class="sec"><div class="st">⚡ 调节变量 ({len(mods)})</div><div class="tags">{"".join(f"<span class=\\'tag mod\\'>{esc(m)}</span>" for m in mods)}</div></div>' if mods else ''}
        <div class="sec"><div class="st">📚 经典文献</div>{ref_text}</div>
      </div>
    </div>
    '''

# Also collect all relationships for network
all_rels = []
for vname, vdata in vars_data.items():
    for a in vdata.get('antecedents', []):
        all_rels.append({'from': a, 'to': vname, 'type': 'a'})
    for c in vdata.get('consequences', []):
        all_rels.append({'from': vname, 'to': c, 'type': 'c'})

# Collect all node names
all_nodes = set()
for r in all_rels:
    all_nodes.add(r['from'])
    all_nodes.add(r['to'])

html = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>管理学变量宇宙 - Management Variable Universe</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Microsoft YaHei',sans-serif;background:#080c18;color:#e2e8f0;min-height:100vh}
.hdr{text-align:center;padding:24px 20px 16px;background:linear-gradient(180deg,rgba(139,92,246,.12),transparent)}
.hdr h1{font-size:2.2rem;background:linear-gradient(90deg,#f472b6,#a78bfa,#60a5fa,#34d399);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.hdr .sub{color:#64748b;font-size:.85rem;margin-top:4px}
.bar{display:flex;justify-content:center;gap:20px;margin:14px 0;flex-wrap:wrap}
.bar .i{background:rgba(255,255,255,.04);padding:8px 16px;border-radius:8px;text-align:center}
.bar .v{font-size:1.3rem;font-weight:700;color:#a78bfa}
.bar .l{font-size:.7rem;color:#475569}
.layout{display:grid;grid-template-columns:1fr 1fr;gap:16px;padding:0 16px 20px;max-width:1400px;margin:0 auto}
.panel{background:rgba(30,41,59,.5);border-radius:12px;padding:14px;border:1px solid rgba(255,255,255,.05)}
.panel h2{font-size:.92rem;font-weight:600;color:#f1f5f9;margin-bottom:10px;padding-bottom:8px;border-bottom:1px solid rgba(255,255,255,.05)}
.sbox{width:100%;padding:7px 11px;border-radius:7px;border:1px solid rgba(255,255,255,.1);background:rgba(15,23,42,.6);color:#e2e8f0;font-size:.85rem;margin-bottom:8px;outline:none}
.sbox:focus{border-color:#a78bfa}
.card{background:rgba(20,27,45,.7);border-radius:10px;padding:12px;margin-bottom:8px;border:1px solid rgba(255,255,255,.04);transition:border-color .15s}
.card:hover{border-color:rgba(167,139,250,.2)}
.card.hl{border-color:#a78bfa;background:rgba(167,139,250,.08)}
.card-hdr h3{font-size:.95rem;display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.zh-name{color:#f1f5f9;font-weight:600}
.en-name{color:#94a3b8;font-size:.82rem}
.def{font-size:.78rem;color:#94a3b8;margin:6px 0 4px;font-style:italic;line-height:1.4}
.dims{font-size:.72rem;color:#64748b}
.card-body{margin-top:8px;padding-top:8px;border-top:1px solid rgba(255,255,255,.04)}
.sec{margin-bottom:10px}
.st{font-size:.78rem;font-weight:600;color:#94a3b8;margin-bottom:4px}
.tags{display:flex;flex-wrap:wrap;gap:4px}
.tag{padding:2px 8px;border-radius:6px;font-size:.72rem;cursor:pointer;transition:all .12s}
.tag:hover{filter:brightness(1.3)}
.tag.ant{background:rgba(96,165,250,.15);color:#93c5fd}
.tag.con{background:rgba(52,211,153,.15);color:#6ee7b7}
.tag.med{background:rgba(251,146,60,.15);color:#fdba74}
.tag.mod{background:rgba(167,139,250,.15);color:#c4b5fd}
.badge{display:inline-block;padding:1px 6px;border-radius:6px;font-size:.68rem;font-weight:500}
/* Network */
#net{height:600px;background:rgba(15,23,42,.3);border-radius:10px;overflow:hidden;position:relative}
#net svg{width:100%;height:100%}
.nn{cursor:pointer}.nn:hover{opacity:.8}
.nl{stroke:rgba(167,139,250,.15)}
.tip{position:fixed;background:rgba(15,23,42,.95);border:1px solid rgba(255,255,255,.15);border-radius:7px;padding:7px 11px;font-size:.78rem;pointer-events:none;z-index:999;opacity:0;transition:opacity .12s;max-width:280px}
::-webkit-scrollbar{width:5px}::-webkit-scrollbar-thumb{background:rgba(100,116,139,.3);border-radius:3px}
@media(max-width:900px){.layout{grid-template-columns:1fr}#net{height:400px}}
</style>
</head>
<body>
<div class="hdr">
<h1>🌌 管理学变量宇宙</h1>
<div class="sub">Management Variable Universe ｜ 27个核心变量 ｜ 定义·量表·前因·后果·中介·调节·经典文献</div>
<div class="bar">
<div class="i"><div class="v">27</div><div class="l">核心变量</div></div>
<div class="i"><div class="v">''' + str(len(all_rels)) + '''</div><div class="l">关系连接</div></div>
<div class="i"><div class="v">''' + str(sum(len(v.get('scales',[])) for v in vars_data.values())) + '''</div><div class="l">经典量表</div></div>
<div class="i"><div class="v">''' + str(sum(len(v.get('key_refs',[])) for v in vars_data.values())) + '''</div><div class="l">经典文献</div></div>
</div>
</div>
<div class="layout">
<div class="panel">
<h2>📋 变量卡片（点击展开详情）</h2>
<input class="sbox" id="sb" placeholder="搜索变量（中英文）…">
<div id="cards" style="max-height:75vh;overflow-y:auto">''' + cards_html + '''</div>
</div>
<div class="panel">
<h2>🕸️ 变量关系网络</h2>
<div id="net"></div>
</div>
</div>
<div class="tip" id="tip"></div>
<script>
const varData=''' + json.dumps({k: {'zh': v.get('name_zh',''), 'ants': v.get('antecedents',[]), 'cons': v.get('consequences',[]), 'dims': v.get('dimensions',[])} for k, v in vars_data.items()}, ensure_ascii=False) + ''';
const nodesData=''' + json.dumps(list(all_nodes)) + ''';
const edgesData=''' + json.dumps(all_rels) + ''';

function toggle(name){
  const el=document.getElementById('body-'+name);
  if(el)el.style.display=el.style.display==='none'?'block':'none';
}
function jumpTo(name){
  const cards=document.querySelectorAll('.card');
  cards.forEach(c=>{c.classList.remove('hl');if(c.dataset.name===name||c.dataset.zh===name){c.classList.add('hl');c.scrollIntoView({behavior:'smooth',block:'center'});const body=c.querySelector('.card-body');if(body)body.style.display='block';}});
}
// Search
document.getElementById('sb').addEventListener('input',e=>{
  const f=e.target.value.toLowerCase();
  document.querySelectorAll('.card').forEach(c=>{
    const n=(c.dataset.name+' '+c.dataset.zh).toLowerCase();
    c.style.display=n.includes(f)?'block':'none';
  });
});

// Network
(function(){
  const container=document.getElementById('net');
  const W=container.clientWidth,H=container.clientHeight;
  const ns='http://www.w3.org/2000/svg';
  const svg=document.createElementNS(ns,'svg');svg.setAttribute('viewBox','0 0 '+W+' '+H);container.appendChild(svg);
  
  const nm={},nodes=[];
  nodesData.forEach(n=>{
    const isCore=!!varData[n];
    const nd={id:n,core:isCore,r:isCore?18:10,x:W/2+(Math.random()-.5)*300,y:H/2+(Math.random()-.5)*300,vx:0,vy:0};
    nodes.push(nd);nm[n]=nd;
  });
  
  const links=[];
  edgesData.forEach(e=>{
    if(nm[e.from]&&nm[e.to])links.push({s:nm[e.from],t:nm[e.to],type:e.type});
  });
  
  const gL=document.createElementNS(ns,'g'),gN=document.createElementNS(ns,'g');svg.appendChild(gL);svg.appendChild(gN);
  links.forEach(l=>{
    const line=document.createElementNS(ns,'line');line.setAttribute('class','nl');
    line.setAttribute('stroke',l.type==='a'?'rgba(96,165,250,.2)':'rgba(52,211,153,.2)');
    line.setAttribute('stroke-width','1');l.el=line;gL.appendChild(line);
  });
  
  const tip=document.getElementById('tip');
  nodes.forEach(n=>{
    const g=document.createElementNS(ns,'g');g.setAttribute('class','nn');
    const c=document.createElementNS(ns,'circle');c.setAttribute('r',n.r);
    c.setAttribute('fill',n.core?'#6366f1':'#334155');c.setAttribute('stroke',n.core?'#a78bfa':'#475569');c.setAttribute('stroke-width',n.core?'2':'1');
    g.appendChild(c);
    const t=document.createElementNS(ns,'text');t.textContent=varData[n.id]?varData[n.id].zh:n.id;
    t.setAttribute('font-size',n.core?'8':'6');t.setAttribute('fill','#cbd5e1');t.setAttribute('text-anchor','middle');t.setAttribute('dy',n.r+10);
    g.appendChild(t);n.el=g;
    g.addEventListener('click',()=>jumpTo(n.id));
    g.addEventListener('mouseenter',ev=>{
      const vd=varData[n.id];
      let html='<b>'+(vd?vd.zh:n.id)+'</b>';
      if(vd)html+='<br><span style="color:#64748b;font-size:.72rem">'+n.id+'</span>';
      if(vd){html+='<br>前因: '+vd.ants.length+'  后果: '+vd.cons.length;}
      tip.innerHTML=html;tip.style.opacity=1;tip.style.left=(ev.clientX+12)+'px';tip.style.top=(ev.clientY-10)+'px';
    });
    g.addEventListener('mousemove',ev=>{tip.style.left=(ev.clientX+12)+'px';tip.style.top=(ev.clientY-10)+'px';});
    g.addEventListener('mouseleave',()=>{tip.style.opacity=0;});
    gN.appendChild(g);
  });
  
  function sim(){
    for(let i=0;i<nodes.length;i++)for(let j=i+1;j<nodes.length;j++){let dx=nodes[j].x-nodes[i].x,dy=nodes[j].y-nodes[i].y,d2=dx*dx+dy*dy||1,f=500/d2,fx=dx*f,fy=dy*f;nodes[i].vx-=fx;nodes[i].vy-=fy;nodes[j].vx+=fx;nodes[j].vy+=fy;}
    links.forEach(l=>{let dx=l.t.x-l.s.x,dy=l.t.y-l.s.y,d=Math.sqrt(dx*dx+dy*dy)||1,f=(d-80)*.003,fx=dx/d*f,fy=dy/d*f;l.s.vx+=fx;l.s.vy+=fy;l.t.vx-=fx;l.t.vy-=fy;});
    nodes.forEach(n=>{n.vx+=(W/2-n.x)*.001;n.vy+=(H/2-n.y)*.001;n.vx*=.85;n.vy*=.85;n.x+=n.vx;n.y+=n.vy;n.x=Math.max(n.r,Math.min(W-n.r,n.x));n.y=Math.max(n.r,Math.min(H-n.r,n.y));});
    nodes.forEach(n=>{n.el.setAttribute('transform','translate('+n.x+','+n.y+')');});
    links.forEach(l=>{l.el.setAttribute('x1',l.s.x);l.el.setAttribute('y1',l.s.y);l.el.setAttribute('x2',l.t.x);l.el.setAttribute('y2',l.t.y);});
  }
  let fr=0;(function r(){sim();fr++;if(fr<200)requestAnimationFrame(r);})();
})();
</script>
</body>
</html>'''

with open(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\variable_universe.html', 'w', encoding='utf-8') as f:
    f.write(html)

import shutil
shutil.copy(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\variable_universe.html', r'C:\Users\Administrator\.openclaw\canvas\documents\theory-db\variable_universe.html')
print(f'Done! {len(html)} bytes')
