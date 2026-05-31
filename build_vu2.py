#!/usr/bin/env python3
"""Build Variable Universe - clean version"""
import json

with open(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\variable_universe.json', 'r', encoding='utf-8') as f:
    vdb = json.load(f)

vars_data = vdb['variables']

def e(s):
    """Escape for HTML"""
    return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('"','&quot;').replace("'","&#39;")

def make_tag(cls, text, onclick=None):
    if onclick:
        return '<span class="tag ' + cls + '" onclick="' + onclick + '">' + e(text) + '</span>'
    return '<span class="tag ' + cls + '">' + e(text) + '</span>'

# Build cards
cards = []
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
    
    trend_map = {'rising_fast': ('🔥 爆发', '#ef4444'), 'rising': ('📈 上升', '#22c55e'), 'stable': ('➡️ 稳定', '#94a3b8'), 'declining': ('📉 下降', '#f97316')}
    trend_text, trend_color = trend_map.get(trend, ('➡️ 稳定', '#94a3b8'))
    
    scale_divs = ''.join('<div style="font-size:.8rem;color:#94a3b8;margin:2px 0">📎 ' + e(s.get('name','')) + ' (' + str(s.get('items','?')) + ' items) [' + e(s.get('source','')) + ']</div>' for s in scales)
    
    ant_tags = ''.join(make_tag('ant', a, "jumpTo('" + e(a) + "')") for a in ants)
    con_tags = ''.join(make_tag('con', c, "jumpTo('" + e(c) + "')") for c in cons)
    med_tags = ''.join(make_tag('med', m) for m in meds)
    mod_tags = ''.join(make_tag('mod', m) for m in mods)
    
    ref_divs = ''.join('<div style="font-size:.75rem;color:#64748b;margin:2px 0">📖 ' + e(r) + '</div>' for r in refs[:5])
    
    med_sec = '<div class="sec"><div class="st">🔄 中介变量 (' + str(len(meds)) + ')</div><div class="tags">' + med_tags + '</div></div>' if meds else ''
    mod_sec = '<div class="sec"><div class="st">⚡ 调节变量 (' + str(len(mods)) + ')</div><div class="tags">' + mod_tags + '</div></div>' if mods else ''
    
    card = '''<div class="card" id="card-''' + e(vname) + '''" data-name="''' + e(vname) + '''" data-zh="''' + e(zh) + '''">
  <div class="card-hdr">
    <h3 onclick="toggle(\'''' + e(vname) + '''')" style="cursor:pointer">
      <span class="zh-name">''' + e(zh) + '''</span>
      <span class="en-name">''' + e(en) + '''</span>
      <span class="badge" style="background:''' + trend_color + '''22;color:''' + trend_color + '''">''' + trend_text + '''</span>
    </h3>
    <div class="def">''' + e(defs) + '''</div>
    <div class="dims">维度: ''' + e(', '.join(dims)) + '''</div>
  </div>
  <div class="card-body" id="body-''' + e(vname) + '''" style="display:none">
    <div class="sec"><div class="st">📐 经典量表</div>''' + scale_divs + '''</div>
    <div class="sec"><div class="st">⬅️ 前因变量 (''' + str(len(ants)) + ''')</div><div class="tags">''' + ant_tags + '''</div></div>
    <div class="sec"><div class="st">➡️ 后果变量 (''' + str(len(cons)) + ''')</div><div class="tags">''' + con_tags + '''</div></div>
    ''' + med_sec + '''
    ''' + mod_sec + '''
    <div class="sec"><div class="st">📚 经典文献</div>''' + ref_divs + '''</div>
  </div>
</div>'''
    cards.append(card)

cards_html = '\n'.join(cards)

# Build all_rels JSON
all_rels = []
all_nodes = set()
for vname, vdata in vars_data.items():
    for a in vdata.get('antecedents', []):
        all_rels.append({'from': a, 'to': vname, 'type': 'a'})
        all_nodes.add(a); all_nodes.add(vname)
    for c in vdata.get('consequences', []):
        all_rels.append({'from': vname, 'to': c, 'type': 'c'})
        all_nodes.add(vname); all_nodes.add(c)

var_data_json = json.dumps({k: {'zh': v.get('name_zh',''), 'ants': v.get('antecedents',[]), 'cons': v.get('consequences',[]), 'dims': v.get('dimensions',[])} for k, v in vars_data.items()}, ensure_ascii=False)
nodes_json = json.dumps(list(all_nodes))
edges_json = json.dumps(all_rels)

total_scales = sum(len(v.get('scales',[])) for v in vars_data.values())
total_refs = sum(len(v.get('key_refs',[])) for v in vars_data.values())

html = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>管理学变量宇宙</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Microsoft YaHei',sans-serif;background:#080c18;color:#e2e8f0;min-height:100vh}
.hdr{text-align:center;padding:24px 20px 16px;background:linear-gradient(180deg,rgba(139,92,246,.12),transparent)}
.hdr h1{font-size:2.2rem;background:linear-gradient(90deg,#f472b6,#a78bfa,#60a5fa,#34d399);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.hdr .sub{color:#64748b;font-size:.85rem;margin-top:4px}
.stats{display:flex;justify-content:center;gap:20px;margin:14px 0;flex-wrap:wrap}
.stats .i{background:rgba(255,255,255,.04);padding:8px 16px;border-radius:8px;text-align:center}
.stats .v{font-size:1.3rem;font-weight:700;color:#a78bfa}
.stats .l{font-size:.7rem;color:#475569}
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
#net{height:600px;background:rgba(15,23,42,.3);border-radius:10px;overflow:hidden}
#net svg{width:100%;height:100%}
.nn{cursor:pointer}.nn:hover{opacity:.8}
.nl{stroke:rgba(167,139,250,.15)}
.tip{position:fixed;background:rgba(15,23,42,.95);border:1px solid rgba(255,255,255,.15);border-radius:7px;padding:7px 11px;font-size:.78rem;pointer-events:none;z-index:999;opacity:0;max-width:280px}
::-webkit-scrollbar{width:5px}::-webkit-scrollbar-thumb{background:rgba(100,116,139,.3)}
@media(max-width:900px){.layout{grid-template-columns:1fr}#net{height:400px}}
</style>
</head>
<body>
<div class="hdr">
<h1>🌌 管理学变量宇宙</h1>
<div class="sub">27个核心变量 · 定义·量表·前因·后果·中介·调节·经典文献</div>
<div class="stats">
<div class="i"><div class="v">''' + str(len(vars_data)) + '''</div><div class="l">核心变量</div></div>
<div class="i"><div class="v">''' + str(len(all_rels)) + '''</div><div class="l">关系连接</div></div>
<div class="i"><div class="v">''' + str(total_scales) + '''</div><div class="l">经典量表</div></div>
<div class="i"><div class="v">''' + str(total_refs) + '''</div><div class="l">经典文献</div></div>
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
var varData=''' + var_data_json + ''';
var nodesData=''' + nodes_json + ''';
var edgesData=''' + edges_json + ''';
function toggle(name){var el=document.getElementById('body-'+name);if(el)el.style.display=el.style.display==='none'?'block':'none';}
function jumpTo(name){document.querySelectorAll('.card').forEach(function(c){c.classList.remove('hl');if(c.dataset.name===name||c.dataset.zh===name){c.classList.add('hl');c.scrollIntoView({behavior:'smooth',block:'center'});var b=c.querySelector('.card-body');if(b)b.style.display='block';}});}
document.getElementById('sb').addEventListener('input',function(e){var f=e.target.value.toLowerCase();document.querySelectorAll('.card').forEach(function(c){c.style.display=(c.dataset.name+' '+c.dataset.zh).toLowerCase().includes(f)?'block':'none';});});
(function(){var container=document.getElementById('net'),W=container.clientWidth,H=container.clientHeight,ns='http://www.w3.org/2000/svg',svg=document.createElementNS(ns,'svg');svg.setAttribute('viewBox','0 0 '+W+' '+H);container.appendChild(svg);
var nm={},nodes=[];nodesData.forEach(function(n){var isC=!!varData[n];var nd={id:n,core:isC,r:isC?18:10,x:W/2+(Math.random()-.5)*300,y:H/2+(Math.random()-.5)*300,vx:0,vy:0};nodes.push(nd);nm[n]=nd;});
var links=[];edgesData.forEach(function(e){if(nm[e.from]&&nm[e.to])links.push({s:nm[e.from],t:nm[e.to],type:e.type});});
var gL=document.createElementNS(ns,'g'),gN=document.createElementNS(ns,'g');svg.appendChild(gL);svg.appendChild(gN);
links.forEach(function(l){var line=document.createElementNS(ns,'line');line.setAttribute('class','nl');line.setAttribute('stroke',l.type==='a'?'rgba(96,165,250,.2)':'rgba(52,211,153,.2)');line.setAttribute('stroke-width','1');l.el=line;gL.appendChild(line);});
var tip=document.getElementById('tip');
nodes.forEach(function(n){var g=document.createElementNS(ns,'g');g.setAttribute('class','nn');var c=document.createElementNS(ns,'circle');c.setAttribute('r',n.r);c.setAttribute('fill',n.core?'#6366f1':'#334155');c.setAttribute('stroke',n.core?'#a78bfa':'#475569');c.setAttribute('stroke-width',n.core?'2':'1');g.appendChild(c);var t=document.createElementNS(ns,'text');t.textContent=varData[n.id]?varData[n.id].zh:n.id;t.setAttribute('font-size',n.core?'8':'6');t.setAttribute('fill','#cbd5e1');t.setAttribute('text-anchor','middle');t.setAttribute('dy',n.r+10);g.appendChild(t);n.el=g;
g.addEventListener('click',function(){jumpTo(n.id);});
g.addEventListener('mouseenter',function(ev){var vd=varData[n.id];var h='<b>'+(vd?vd.zh:n.id)+'</b>';if(vd)h+='<br><span style="color:#64748b;font-size:.72rem">'+n.id+'</span>';if(vd)h+='<br>前因: '+vd.ants.length+' 后果: '+vd.cons.length;tip.innerHTML=h;tip.style.opacity=1;tip.style.left=(ev.clientX+12)+'px';tip.style.top=(ev.clientY-10)+'px';});
g.addEventListener('mousemove',function(ev){tip.style.left=(ev.clientX+12)+'px';tip.style.top=(ev.clientY-10)+'px';});
g.addEventListener('mouseleave',function(){tip.style.opacity=0;});
gN.appendChild(g);});
function sim(){for(var i=0;i<nodes.length;i++)for(var j=i+1;j<nodes.length;j++){var dx=nodes[j].x-nodes[i].x,dy=nodes[j].y-nodes[i].y,d2=dx*dx+dy*dy||1,f=500/d2,fx=dx*f,fy=dy*f;nodes[i].vx-=fx;nodes[i].vy-=fy;nodes[j].vx+=fx;nodes[j].vy+=fy;}links.forEach(function(l){var dx=l.t.x-l.s.x,dy=l.t.y-l.s.y,d=Math.sqrt(dx*dx+dy*dy)||1,f=(d-80)*.003,fx=dx/d*f,fy=dy/d*f;l.s.vx+=fx;l.s.vy+=fy;l.t.vx-=fx;l.t.vy-=fy;});nodes.forEach(function(n){n.vx+=(W/2-n.x)*.001;n.vy+=(H/2-n.y)*.001;n.vx*=.85;n.vy*=.85;n.x+=n.vx;n.y+=n.vy;n.x=Math.max(n.r,Math.min(W-n.r,n.x));n.y=Math.max(n.r,Math.min(H-n.r,n.y));});nodes.forEach(function(n){n.el.setAttribute('transform','translate('+n.x+','+n.y+')');});links.forEach(function(l){l.el.setAttribute('x1',l.s.x);l.el.setAttribute('y1',l.s.y);l.el.setAttribute('x2',l.t.x);l.el.setAttribute('y2',l.t.y);});}
var fr=0;(function r(){sim();fr++;if(fr<200)requestAnimationFrame(r);})();
})();
</script>
</body>
</html>'''

with open(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\variable_universe.html', 'w', encoding='utf-8') as f:
    f.write(html)

import shutil
shutil.copy(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\variable_universe.html', r'C:\Users\Administrator\.openclaw\canvas\documents\theory-db\variable_universe.html')
print(f'Done! {len(html)} bytes')
