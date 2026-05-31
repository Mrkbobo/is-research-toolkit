#!/usr/bin/env python3
"""Generate standalone HTML with NO external dependencies"""
import json

# Load the data
with open('theory_relationship_db.json', 'r', encoding='utf-8') as f:
    db_json = f.read()

html = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>管理学理论图谱 - MISQ/ISR/JMIS/JAIS (2015-2025)</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Microsoft YaHei', sans-serif; background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%); color: #e2e8f0; min-height: 100vh; }
        .header { text-align: center; padding: 30px 20px 20px; border-bottom: 1px solid rgba(255,255,255,0.08); }
        .header h1 { font-size: 2rem; background: linear-gradient(90deg, #60a5fa, #a78bfa, #f472b6); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
        .header .sub { color: #64748b; font-size: 0.95rem; margin-top: 6px; }
        .stats { display: flex; justify-content: center; gap: 32px; margin-top: 16px; flex-wrap: wrap; }
        .stats .s { text-align: center; }
        .stats .v { font-size: 1.6rem; font-weight: 700; color: #60a5fa; }
        .stats .l { font-size: 0.8rem; color: #475569; }
        .layout { display: grid; grid-template-columns: 260px 1fr 320px; gap: 16px; padding: 16px; max-width: 1500px; margin: 0 auto; min-height: 80vh; }
        .panel { background: rgba(30,41,59,0.7); border-radius: 14px; padding: 16px; border: 1px solid rgba(255,255,255,0.06); }
        .panel h2 { font-size: 1rem; font-weight: 600; color: #f1f5f9; margin-bottom: 12px; padding-bottom: 8px; border-bottom: 1px solid rgba(255,255,255,0.06); }
        input.search { width: 100%; padding: 8px 12px; border-radius: 8px; border: 1px solid rgba(255,255,255,0.1); background: rgba(15,23,42,0.6); color: #e2e8f0; font-size: 0.9rem; margin-bottom: 10px; outline: none; }
        input.search:focus { border-color: #60a5fa; }
        input.search::placeholder { color: #475569; }
        .vlist { max-height: 65vh; overflow-y: auto; }
        .vitem { padding: 8px 10px; margin: 3px 0; border-radius: 8px; cursor: pointer; display: flex; justify-content: space-between; align-items: center; transition: background 0.15s; font-size: 0.88rem; }
        .vitem:hover { background: rgba(96,165,250,0.15); }
        .vitem.active { background: rgba(96,165,250,0.25); border-left: 3px solid #60a5fa; }
        .vitem .cnt { background: rgba(96,165,250,0.2); color: #93c5fd; padding: 1px 7px; border-radius: 10px; font-size: 0.75rem; }
        .empty { text-align: center; padding: 50px 20px; color: #475569; }
        .empty .icon { font-size: 2.5rem; margin-bottom: 10px; }
        .detail h3 { margin-bottom: 12px; }
        .section { margin-bottom: 16px; }
        .section .stitle { font-size: 0.85rem; font-weight: 600; color: #94a3b8; margin-bottom: 8px; }
        .tcard { background: rgba(96,165,250,0.08); border-radius: 10px; padding: 12px; margin-bottom: 8px; border-left: 3px solid #60a5fa; cursor: pointer; transition: background 0.15s; }
        .tcard:hover { background: rgba(96,165,250,0.15); }
        .tcard h4 { color: #f1f5f9; font-size: 0.92rem; margin-bottom: 3px; }
        .tcard .meta { font-size: 0.8rem; color: #64748b; }
        .mitem { padding: 7px 10px; margin: 3px 0; border-radius: 8px; font-size: 0.85rem; }
        .mitem.med { background: rgba(52,211,153,0.08); border-left: 3px solid #34d399; }
        .mitem.mod { background: rgba(251,146,60,0.08); border-left: 3px solid #fb923c; }
        .badge { display: inline-block; padding: 1px 7px; border-radius: 8px; font-size: 0.7rem; font-weight: 500; margin-right: 4px; }
        .badge.med { background: rgba(52,211,153,0.2); color: #34d399; }
        .badge.mod { background: rgba(251,146,60,0.2); color: #fb923c; }
        .badge.th { background: rgba(96,165,250,0.2); color: #93c5fd; }
        .tags { display: flex; flex-wrap: wrap; gap: 5px; }
        .tags .badge { cursor: pointer; }
        .tags .badge:hover { filter: brightness(1.3); }
        /* Network */
        .netwrap { position: relative; height: 520px; overflow: hidden; background: rgba(15,23,42,0.4); border-radius: 10px; }
        .netwrap svg { width: 100%; height: 100%; }
        .nnode { cursor: pointer; transition: opacity 0.15s; }
        .nnode:hover { opacity: 0.8; }
        .nnode circle { transition: stroke-width 0.15s, stroke 0.15s; }
        .nnode.hl circle { stroke-width: 4; stroke: #fbbf24 !important; }
        .nlink { stroke: rgba(96,165,250,0.2); }
        /* Tooltip */
        .tip { position: fixed; background: rgba(15,23,42,0.95); border: 1px solid rgba(255,255,255,0.15); border-radius: 8px; padding: 8px 12px; font-size: 0.82rem; pointer-events: none; z-index: 999; opacity: 0; transition: opacity 0.15s; max-width: 260px; }
        ::-webkit-scrollbar { width: 5px; }
        ::-webkit-scrollbar-thumb { background: rgba(100,116,139,0.4); border-radius: 3px; }
        @media (max-width: 1100px) { .layout { grid-template-columns: 1fr; } .netwrap { height: 400px; } }
    </style>
</head>
<body>
<div class="header">
    <h1>📊 管理学理论图谱</h1>
    <div class="sub">MISQ · ISR · JMIS · JAIS ｜ 2015–2025 ｜ 点击变量查看理论·中介·调节关系</div>
    <div class="stats">
        <div class="s"><div class="v">800</div><div class="l">论文</div></div>
        <div class="s"><div class="v" id="st">0</div><div class="l">理论</div></div>
        <div class="s"><div class="v" id="sv">0</div><div class="l">变量</div></div>
        <div class="s"><div class="v">4</div><div class="l">顶刊</div></div>
    </div>
</div>
<div class="layout">
    <div class="panel">
        <h2>🔍 核心变量</h2>
        <input class="search" id="sbox" placeholder="搜索变量…">
        <div class="vlist" id="vl"></div>
    </div>
    <div class="panel">
        <h2>🕸️ 理论–变量关系网络</h2>
        <div class="netwrap" id="net"></div>
    </div>
    <div class="panel">
        <h2>📋 详情</h2>
        <div id="det"><div class="empty"><div class="icon">👆</div>点击左侧变量或图中节点</div></div>
    </div>
</div>
<div class="tip" id="tip"></div>
<script>
const D = ''' + db_json + ''';
const T = D.theories, V = D.variables;

// Helpers
const cap = s => s.charAt(0).toUpperCase() + s.slice(1);
const esc = s => s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&#39;');

// Stats
document.getElementById('st').textContent = Object.keys(T).length;
document.getElementById('sv').textContent = Object.keys(V).length;

// Variable list
function renderVList(filter) {
    const el = document.getElementById('vl');
    const items = Object.entries(V).sort((a,b) => b[1].paper_count - a[1].paper_count);
    el.innerHTML = items.filter(([n]) => !filter || n.toLowerCase().includes(filter)).map(([n,d]) =>
        '<div class="vitem" data-v="'+esc(n)+'" onclick="selV(\\''+esc(n)+'\\')"><span>'+esc(cap(n))+'</span><span class="cnt">'+d.paper_count+'</span></div>'
    ).join('');
}
renderVList();

document.getElementById('sbox').addEventListener('input', e => renderVList(e.target.value.toLowerCase()));

// Select variable
function selV(name) {
    document.querySelectorAll('.vitem').forEach(el => el.classList.toggle('active', el.dataset.v === name));
    const vd = V[name]; if (!vd) return;
    const ths = vd.theories || [];
    const meds = [], mods = [];
    ths.forEach(t => { const td = T[t]; if (td) { if (td.mediation_papers) meds.push(t); if (td.moderation_papers) mods.push(t); }});
    let h = '<div class="detail"><h3 style="color:#34d399">📊 '+esc(cap(name))+'</h3><p style="color:#94a3b8;margin-bottom:12px">论文数: <b>'+vd.paper_count+'</b></p>';
    h += '<div class="section"><div class="stitle">🔗 相关理论</div>';
    ths.forEach(t => { const td = T[t]; h += '<div class="tcard" onclick="selT(\\''+esc(t)+'\\')"><h4>'+esc(t)+'</h4><div class="meta">'+(td?td.paper_count:0)+' 篇论文</div></div>'; });
    h += '</div>';
    h += '<div class="section"><div class="stitle">🔄 常见中介</div>';
    if (meds.length) meds.forEach(t => { const td = T[t]; h += '<div class="mitem med"><span class="badge med">中介</span> '+esc(t)+'<div style="font-size:0.78rem;color:#64748b;margin-top:3px">'+(td?td.mediation_papers:0)+' 篇涉及中介效应</div></div>'; });
    else h += '<p style="color:#475569;font-size:0.85rem">暂无中介角色记录</p>';
    h += '</div>';
    h += '<div class="section"><div class="stitle">⚡ 常见调节</div>';
    if (mods.length) mods.forEach(t => { const td = T[t]; h += '<div class="mitem mod"><span class="badge mod">调节</span> '+esc(t)+'<div style="font-size:0.78rem;color:#64748b;margin-top:3px">'+(td?td.moderation_papers:0)+' 篇涉及调节效应</div></div>'; });
    else h += '<p style="color:#475569;font-size:0.85rem">暂无调节角色记录</p>';
    h += '</div></div>';
    document.getElementById('det').innerHTML = h;
    hlNode(name);
}

// Select theory
function selT(name) {
    document.querySelectorAll('.vitem').forEach(el => el.classList.remove('active'));
    const td = T[name]; if (!td) return;
    let h = '<div class="detail"><h3 style="color:#60a5fa">📚 '+esc(name)+'</h3>';
    h += '<p style="color:#94a3b8">论文: <b>'+td.paper_count+'</b> ｜ 期刊: '+(td.journals||[]).join(', ')+'</p>';
    h += '<div class="section" style="margin-top:12px"><div class="stitle">🎯 核心变量</div><div class="tags">';
    (td.core_variables||[]).forEach(v => h += '<span class="badge th" onclick="selV(\\''+esc(v)+'\\')">'+esc(v)+'</span>');
    h += '</div></div>';
    h += '<div class="section"><div class="stitle">📊 高频变量</div>';
    (td.top_variables||[]).slice(0,8).forEach(([v,c]) => h += '<div class="vitem" onclick="selV(\\''+esc(v)+'\\')"><span>'+esc(cap(v))+'</span><span class="cnt">'+c+'</span></div>');
    h += '</div>';
    h += '<div class="section"><div class="mitem med"><span class="badge med">中介</span> 中介效应论文: '+(td.mediation_papers||0)+' 篇</div>';
    h += '<div class="mitem mod"><span class="badge mod">调节</span> 调节效应论文: '+(td.moderation_papers||0)+' 篇</div></div>';
    h += '</div>';
    document.getElementById('det').innerHTML = h;
    hlNode(name);
}

// Simple force-directed network (pure JS, no D3)
(function() {
    const container = document.getElementById('net');
    const W = container.clientWidth, H = container.clientHeight;
    const ns = 'http://www.w3.org/2000/svg';
    const svg = document.createElementNS(ns, 'svg');
    svg.setAttribute('viewBox', '0 0 '+W+' '+H);
    container.appendChild(svg);

    // Build nodes
    const nodes = [], nmap = {};
    Object.entries(T).forEach(([n,d]) => {
        const nd = {id:n, type:'theory', r: Math.sqrt(d.paper_count)*4+8, papers:d.paper_count, x:W/2+(Math.random()-0.5)*200, y:H/2+(Math.random()-0.5)*200, vx:0, vy:0};
        nodes.push(nd); nmap[n] = nd;
    });
    Object.entries(V).filter(([,d]) => d.paper_count >= 3).forEach(([n,d]) => {
        const nd = {id:n, type:'variable', r: Math.sqrt(d.paper_count)*3+5, papers:d.paper_count, x:W/2+(Math.random()-0.5)*300, y:H/2+(Math.random()-0.5)*300, vx:0, vy:0};
        nodes.push(nd); nmap[n] = nd;
    });

    // Build links
    const links = [];
    Object.entries(T).forEach(([tn,td]) => {
        (td.top_variables||[]).forEach(([vn,c]) => {
            if (c >= 2 && nmap[vn]) links.push({s:nmap[tn], t:nmap[vn], w:c});
        });
    });

    // Draw
    const gLinks = document.createElementNS(ns, 'g');
    const gNodes = document.createElementNS(ns, 'g');
    svg.appendChild(gLinks); svg.appendChild(gNodes);

    links.forEach(l => {
        const line = document.createElementNS(ns, 'line');
        line.setAttribute('class','nlink');
        line.setAttribute('stroke-width', Math.sqrt(l.w));
        l.el = line;
        gLinks.appendChild(line);
    });

    const tip = document.getElementById('tip');
    nodes.forEach(n => {
        const g = document.createElementNS(ns, 'g');
        g.setAttribute('class','nnode');
        const c = document.createElementNS(ns, 'circle');
        c.setAttribute('r', n.r);
        c.setAttribute('fill', n.type==='theory' ? '#6366f1' : '#10b981');
        c.setAttribute('stroke', n.type==='theory' ? '#818cf8' : '#34d399');
        c.setAttribute('stroke-width', 2);
        g.appendChild(c);
        const t = document.createElementNS(ns, 'text');
        t.textContent = n.type==='theory' ? n.id.split('(')[0].trim() : cap(n.id);
        t.setAttribute('font-size', n.type==='theory' ? '9' : '8');
        t.setAttribute('fill','#cbd5e1');
        t.setAttribute('text-anchor','middle');
        t.setAttribute('dy', n.r + 12);
        g.appendChild(t);
        n.el = g; n.circ = c;

        g.addEventListener('click', () => { if (n.type==='variable') selV(n.id); else selT(n.id); });
        g.addEventListener('mouseenter', e => {
            tip.innerHTML = '<b>'+esc(n.id)+'</b><br>'+(n.type==='theory'?'理论':'变量')+' ｜ '+n.papers+' 篇';
            tip.style.opacity = 1;
            tip.style.left = (e.clientX+12)+'px'; tip.style.top = (e.clientY-10)+'px';
        });
        g.addEventListener('mousemove', e => { tip.style.left = (e.clientX+12)+'px'; tip.style.top = (e.clientY-10)+'px'; });
        g.addEventListener('mouseleave', () => { tip.style.opacity = 0; });
        gNodes.appendChild(g);
    });

    // Physics sim
    function sim() {
        const alpha = 0.3;
        // Repulsion
        for (let i = 0; i < nodes.length; i++) {
            for (let j = i+1; j < nodes.length; j++) {
                let dx = nodes[j].x - nodes[i].x, dy = nodes[j].y - nodes[i].y;
                let d2 = dx*dx + dy*dy || 1;
                let f = 800 / d2;
                let fx = dx*f, fy = dy*f;
                nodes[i].vx -= fx; nodes[i].vy -= fy;
                nodes[j].vx += fx; nodes[j].vy += fy;
            }
        }
        // Attract links
        links.forEach(l => {
            let dx = l.t.x - l.s.x, dy = l.t.y - l.s.y;
            let d = Math.sqrt(dx*dx+dy*dy) || 1;
            let f = (d - 120) * 0.005;
            let fx = dx/d*f, fy = dy/d*f;
            l.s.vx += fx; l.s.vy += fy;
            l.t.vx -= fx; l.t.vy -= fy;
        });
        // Center gravity
        nodes.forEach(n => {
            n.vx += (W/2 - n.x) * 0.001;
            n.vy += (H/2 - n.y) * 0.001;
        });
        // Apply
        nodes.forEach(n => {
            n.vx *= 0.85; n.vy *= 0.85;
            n.x += n.vx; n.y += n.vy;
            n.x = Math.max(n.r, Math.min(W-n.r, n.x));
            n.y = Math.max(n.r, Math.min(H-n.r, n.y));
        });
        // Render
        nodes.forEach(n => { n.el.setAttribute('transform','translate('+n.x+','+n.y+')'); });
        links.forEach(l => {
            l.el.setAttribute('x1',l.s.x); l.el.setAttribute('y1',l.s.y);
            l.el.setAttribute('x2',l.t.x); l.el.setAttribute('y2',l.t.y);
        });
    }
    let running = true;
    function loop() { sim(); if (running) requestAnimationFrame(loop); }
    // Run 300 frames then stop
    let frames = 0;
    function limitedLoop() { sim(); frames++; if (frames < 300) requestAnimationFrame(limitedLoop); }
    limitedLoop();

    // Drag
    let dragN = null, offX = 0, offY = 0;
    svg.addEventListener('mousedown', e => {
        const rect = svg.getBoundingClientRect();
        const sx = W/rect.width, sy = H/rect.height;
        const mx = (e.clientX - rect.left)*sx, my = (e.clientY - rect.top)*sy;
        for (const n of nodes) {
            if (Math.hypot(n.x-mx, n.y-my) < n.r+4) { dragN = n; offX = n.x-mx; offY = n.y-my; frames = 0; limitedLoop(); break; }
        }
    });
    svg.addEventListener('mousemove', e => {
        if (!dragN) return;
        const rect = svg.getBoundingClientRect();
        const sx = W/rect.width, sy = H/rect.height;
        dragN.x = (e.clientX - rect.left)*sx + offX;
        dragN.y = (e.clientY - rect.top)*sy + offY;
    });
    svg.addEventListener('mouseup', () => { dragN = null; });

    // Highlight
    window.hlNode = function(id) {
        nodes.forEach(n => n.el.classList.toggle('hl', n.id === id));
    };
})();
</script>
</body>
</html>'''

with open('standalone.html', 'w', encoding='utf-8') as f:
    f.write(html)

import shutil
shutil.copy('standalone.html', r'C:\Users\Administrator\.openclaw\canvas\documents\theory-db\index.html')
print(f'Done! {len(html)} bytes, zero external dependencies')
