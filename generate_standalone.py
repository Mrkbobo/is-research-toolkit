#!/usr/bin/env python3
"""Generate standalone HTML with embedded JSON data"""
import json

# Load the data
with open('theory_relationship_db.json', 'r', encoding='utf-8') as f:
    db_json = f.read()

# Escape for JavaScript
db_json_escaped = db_json.replace('\\', '\\\\').replace("'", "\\'").replace('\n', '\\n')

html = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>管理学理论图谱 - MISQ/ISR/JMIS/JAIS (2015-2025)</title>
    <script src="https://d3js.org/d3.v7.min.js"></script>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: linear-gradient(135deg, #0c1220 0%, #1a2332 100%); color: #e0e6ed; min-height: 100vh; }
        .container { max-width: 1600px; margin: 0 auto; padding: 20px; }
        header { text-align: center; padding: 30px 0; border-bottom: 1px solid rgba(255,255,255,0.1); margin-bottom: 30px; }
        h1 { font-size: 2.5rem; background: linear-gradient(90deg, #60a5fa, #a78bfa, #f472b6); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 10px; }
        .subtitle { color: #94a3b8; font-size: 1.1rem; }
        .stats-bar { display: flex; justify-content: center; gap: 40px; margin-top: 20px; flex-wrap: wrap; }
        .stat { text-align: center; }
        .stat-value { font-size: 2rem; font-weight: bold; color: #60a5fa; }
        .stat-label { font-size: 0.9rem; color: #64748b; }
        .main-layout { display: grid; grid-template-columns: 280px 1fr 320px; gap: 20px; min-height: 70vh; }
        .panel { background: rgba(30, 41, 59, 0.8); border-radius: 16px; padding: 20px; border: 1px solid rgba(255,255,255,0.1); }
        .panel-title { font-size: 1.1rem; font-weight: 600; color: #f1f5f9; margin-bottom: 15px; padding-bottom: 10px; border-bottom: 1px solid rgba(255,255,255,0.1); }
        .variable-list { max-height: 60vh; overflow-y: auto; }
        .variable-item { padding: 10px 12px; margin: 4px 0; border-radius: 8px; cursor: pointer; transition: all 0.2s; display: flex; justify-content: space-between; align-items: center; }
        .variable-item:hover { background: rgba(96, 165, 250, 0.2); }
        .variable-item.active { background: linear-gradient(90deg, rgba(96, 165, 250, 0.3), rgba(167, 139, 250, 0.2)); border-left: 3px solid #60a5fa; }
        .var-name { font-weight: 500; }
        .var-count { background: rgba(96, 165, 250, 0.2); color: #60a5fa; padding: 2px 8px; border-radius: 12px; font-size: 0.8rem; }
        .viz-container { position: relative; min-height: 500px; }
        #network-svg { width: 100%; height: 500px; }
        .theory-node, .variable-node { cursor: pointer; transition: all 0.3s; }
        .theory-node:hover, .variable-node:hover { filter: brightness(1.2); }
        .link { stroke-opacity: 0.6; }
        .detail-section { margin-bottom: 20px; }
        .detail-title { font-size: 0.95rem; font-weight: 600; color: #94a3b8; margin-bottom: 10px; display: flex; align-items: center; gap: 8px; }
        .theory-card { background: linear-gradient(135deg, rgba(96, 165, 250, 0.1), rgba(167, 139, 250, 0.1)); border-radius: 12px; padding: 15px; margin-bottom: 10px; border-left: 3px solid #60a5fa; cursor: pointer; }
        .theory-card:hover { background: linear-gradient(135deg, rgba(96, 165, 250, 0.2), rgba(167, 139, 250, 0.2)); }
        .theory-card h4 { color: #f1f5f9; margin-bottom: 5px; }
        .theory-card .meta { font-size: 0.85rem; color: #94a3b8; }
        .mediator-item, .moderator-item { padding: 8px 12px; margin: 4px 0; border-radius: 8px; background: rgba(52, 211, 153, 0.1); border-left: 3px solid #34d399; }
        .moderator-item { background: rgba(251, 146, 60, 0.1); border-left: 3px solid #fb923c; }
        .badge { display: inline-block; padding: 2px 8px; border-radius: 10px; font-size: 0.75rem; font-weight: 500; }
        .badge-mediator { background: rgba(52, 211, 153, 0.2); color: #34d399; }
        .badge-moderator { background: rgba(251, 146, 60, 0.2); color: #fb923c; }
        .badge-theory { background: rgba(96, 165, 250, 0.2); color: #60a5fa; }
        .search-box { width: 100%; padding: 10px 15px; border-radius: 8px; border: 1px solid rgba(255,255,255,0.1); background: rgba(15, 23, 42, 0.5); color: #e0e6ed; font-size: 0.95rem; margin-bottom: 15px; }
        .search-box:focus { outline: none; border-color: #60a5fa; }
        .search-box::placeholder { color: #64748b; }
        .empty-state { text-align: center; padding: 40px 20px; color: #64748b; }
        .empty-state .icon { font-size: 3rem; margin-bottom: 15px; }
        ::-webkit-scrollbar { width: 6px; }
        ::-webkit-scrollbar-track { background: rgba(30, 41, 59, 0.5); }
        ::-webkit-scrollbar-thumb { background: rgba(100, 116, 139, 0.5); border-radius: 3px; }
        .tooltip { position: absolute; background: rgba(15, 23, 42, 0.95); border: 1px solid rgba(255,255,255,0.2); border-radius: 8px; padding: 10px 15px; font-size: 0.9rem; pointer-events: none; z-index: 100; max-width: 300px; }
        @media (max-width: 1200px) { .main-layout { grid-template-columns: 1fr; } }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>📊 管理学理论图谱</h1>
            <p class="subtitle">MISQ · ISR · JMIS · JAIS | 2015-2025 | 理论-变量-中介-调节关系数据库</p>
            <div class="stats-bar">
                <div class="stat"><div class="stat-value">800</div><div class="stat-label">分析论文数</div></div>
                <div class="stat"><div class="stat-value" id="total-theories">0</div><div class="stat-label">理论框架</div></div>
                <div class="stat"><div class="stat-value" id="total-variables">0</div><div class="stat-label">核心变量</div></div>
                <div class="stat"><div class="stat-value">4</div><div class="stat-label">顶刊来源</div></div>
            </div>
        </header>
        <div class="main-layout">
            <div class="panel">
                <div class="panel-title">🔍 核心变量</div>
                <input type="text" class="search-box" id="variable-search" placeholder="搜索变量...">
                <div class="variable-list" id="variable-list"></div>
            </div>
            <div class="panel">
                <div class="panel-title">🕸️ 理论-变量关系网络</div>
                <div class="viz-container"><svg id="network-svg"></svg></div>
            </div>
            <div class="panel">
                <div class="panel-title">📋 详情面板</div>
                <div id="detail-content">
                    <div class="empty-state">
                        <div class="icon">👆</div>
                        <p>点击左侧变量或图中节点<br>查看详细信息</p>
                    </div>
                </div>
            </div>
        </div>
    </div>
    <script>
        const dbData = JSON.parse(\'''' + db_json_escaped + '''\');
        
        function formatVariableName(name) {
            return name.charAt(0).toUpperCase() + name.slice(1);
        }
        
        function populateVariableList() {
            const container = document.getElementById('variable-list');
            const sortedVars = Object.entries(dbData.variables).sort((a, b) => b[1].paper_count - a[1].paper_count);
            container.innerHTML = sortedVars.map(([name, data]) => 
                '<div class="variable-item" data-variable="' + name + '" onclick="selectVariable(\\'' + name.replace(/'/g, "\\\\'") + '\\')">' +
                '<span class="var-name">' + formatVariableName(name) + '</span>' +
                '<span class="var-count">' + data.paper_count + '</span></div>'
            ).join('');
        }
        
        function selectVariable(varName) {
            document.querySelectorAll('.variable-item').forEach(item => {
                item.classList.remove('active');
                if (item.dataset.variable === varName) item.classList.add('active');
            });
            
            const varData = dbData.variables[varName];
            if (!varData) return;
            
            const relatedTheories = varData.theories || [];
            const mediatorTheories = [];
            const moderatorTheories = [];
            
            for (const theoryName of relatedTheories) {
                const theoryData = dbData.theories[theoryName];
                if (theoryData) {
                    if (theoryData.mediation_papers > 0) mediatorTheories.push(theoryName);
                    if (theoryData.moderation_papers > 0) moderatorTheories.push(theoryName);
                }
            }
            
            let html = '<div class="detail-section"><h3 style="color: #34d399; margin-bottom: 15px;">📊 ' + formatVariableName(varName) + '</h3>' +
                '<p style="color: #94a3b8; margin-bottom: 10px;">出现论文数: <strong>' + varData.paper_count + '</strong></p></div>';
            
            html += '<div class="detail-section"><div class="detail-title">🔗 相关理论</div>';
            for (const theory of relatedTheories) {
                const t = dbData.theories[theory];
                html += '<div class="theory-card" onclick="selectTheory(\\'' + theory.replace(/'/g, "\\\\'") + '\\')">' +
                    '<h4>' + theory + '</h4><div class="meta">' + (t ? t.paper_count : 0) + ' 篇论文</div></div>';
            }
            html += '</div>';
            
            html += '<div class="detail-section"><div class="detail-title">🔄 常见中介作用</div>';
            if (mediatorTheories.length > 0) {
                for (const theory of mediatorTheories) {
                    const t = dbData.theories[theory];
                    html += '<div class="mediator-item"><span class="badge badge-mediator">中介</span> ' + theory +
                        '<div style="font-size: 0.8rem; color: #64748b; margin-top: 4px;">' + (t ? t.mediation_papers : 0) + ' 篇论文涉及中介效应</div></div>';
                }
            } else {
                html += '<p style="color: #64748b;">暂无明确中介角色记录</p>';
            }
            html += '</div>';
            
            html += '<div class="detail-section"><div class="detail-title">⚡ 常见调节作用</div>';
            if (moderatorTheories.length > 0) {
                for (const theory of moderatorTheories) {
                    const t = dbData.theories[theory];
                    html += '<div class="moderator-item"><span class="badge badge-moderator">调节</span> ' + theory +
                        '<div style="font-size: 0.8rem; color: #64748b; margin-top: 4px;">' + (t ? t.moderation_papers : 0) + ' 篇论文涉及调节效应</div></div>';
                }
            } else {
                html += '<p style="color: #64748b;">暂无明确调节角色记录</p>';
            }
            html += '</div>';
            
            document.getElementById('detail-content').innerHTML = html;
            highlightNode(varName, 'variable');
        }
        
        function selectTheory(theoryName) {
            document.querySelectorAll('.variable-item').forEach(item => item.classList.remove('active'));
            const theoryData = dbData.theories[theoryName];
            if (!theoryData) return;
            
            let html = '<div class="detail-section"><h3 style="color: #60a5fa; margin-bottom: 15px;">📚 ' + theoryName + '</h3>' +
                '<p style="color: #94a3b8;">论文数: <strong>' + theoryData.paper_count + '</strong></p>' +
                '<p style="color: #94a3b8;">涉及期刊: ' + (theoryData.journals ? theoryData.journals.join(', ') : 'N/A') + '</p></div>';
            
            html += '<div class="detail-section"><div class="detail-title">🎯 核心变量</div><div style="display: flex; flex-wrap: wrap; gap: 5px;">';
            for (const v of (theoryData.core_variables || [])) {
                html += '<span class="badge badge-theory">' + v + '</span>';
            }
            html += '</div></div>';
            
            html += '<div class="detail-section"><div class="detail-title">📊 研究中高频变量</div>';
            for (const [v, count] of (theoryData.top_variables || []).slice(0, 8)) {
                html += '<div class="variable-item" onclick="selectVariable(\\'' + v.replace(/'/g, "\\\\'") + '\\')">' +
                    '<span class="var-name">' + formatVariableName(v) + '</span><span class="var-count">' + count + '</span></div>';
            }
            html += '</div>';
            
            html += '<div class="detail-section"><div class="detail-title">🔄 中介效应研究</div>' +
                '<div class="mediator-item"><span class="badge badge-mediator">中介</span> 涉及中介效应的论文: ' + (theoryData.mediation_papers || 0) + ' 篇</div></div>';
            
            html += '<div class="detail-section"><div class="detail-title">⚡ 调节效应研究</div>' +
                '<div class="moderator-item"><span class="badge badge-moderator">调节</span> 涉及调节效应的论文: ' + (theoryData.moderation_papers || 0) + ' 篇</div></div>';
            
            document.getElementById('detail-content').innerHTML = html;
            highlightNode(theoryName, 'theory');
        }
        
        function highlightNode(nodeId, type) {
            d3.selectAll('.theory-node, .variable-node').each(function(d) {
                const circle = d3.select(this).select('circle');
                if (d.id === nodeId) {
                    circle.attr('stroke-width', 4).attr('stroke', type === 'theory' ? '#f472b6' : '#fbbf24');
                } else {
                    circle.attr('stroke-width', 2).attr('stroke', d.type === 'theory' ? '#60a5fa' : '#34d399');
                }
            });
        }
        
        function createNetworkVisualization() {
            const svg = d3.select('#network-svg');
            const width = svg.node().clientWidth || 800;
            const height = svg.node().clientHeight || 500;
            svg.selectAll('*').remove();
            
            const theoryNodes = Object.entries(dbData.theories).map(([name, data]) => ({
                id: name, type: 'theory', size: Math.sqrt(data.paper_count) * 5, papers: data.paper_count
            }));
            
            const variableNodes = Object.entries(dbData.variables)
                .filter(([_, data]) => data.paper_count >= 3)
                .map(([name, data]) => ({
                    id: name, type: 'variable', size: Math.sqrt(data.paper_count) * 3, papers: data.paper_count
                }));
            
            const nodes = [...theoryNodes, ...variableNodes];
            const links = [];
            
            for (const [theoryName, theoryData] of Object.entries(dbData.theories)) {
                if (theoryData.top_variables) {
                    for (const [varName, count] of theoryData.top_variables) {
                        if (count >= 2 && dbData.variables[varName]) {
                            links.push({ source: theoryName, target: varName, value: count });
                        }
                    }
                }
            }
            
            const defs = svg.append('defs');
            const theoryGrad = defs.append('radialGradient').attr('id', 'theoryGradient');
            theoryGrad.append('stop').attr('offset', '0%').attr('stop-color', '#818cf8');
            theoryGrad.append('stop').attr('offset', '100%').attr('stop-color', '#4f46e5');
            const varGrad = defs.append('radialGradient').attr('id', 'variableGradient');
            varGrad.append('stop').attr('offset', '0%').attr('stop-color', '#6ee7b7');
            varGrad.append('stop').attr('offset', '100%').attr('stop-color', '#059669');
            
            const simulation = d3.forceSimulation(nodes)
                .force('link', d3.forceLink(links).id(d => d.id).distance(100))
                .force('charge', d3.forceManyBody().strength(-200))
                .force('center', d3.forceCenter(width / 2, height / 2))
                .force('collision', d3.forceCollide().radius(d => d.size + 10));
            
            const link = svg.append('g').selectAll('line').data(links).enter().append('line')
                .attr('class', 'link').attr('stroke', 'rgba(96, 165, 250, 0.3)').attr('stroke-width', d => Math.sqrt(d.value));
            
            const node = svg.append('g').selectAll('g').data(nodes).enter().append('g')
                .attr('class', d => d.type === 'theory' ? 'theory-node' : 'variable-node')
                .call(d3.drag().on('start', dragstarted).on('drag', dragged).on('end', dragended));
            
            node.append('circle').attr('r', d => d.size)
                .attr('fill', d => d.type === 'theory' ? 'url(#theoryGradient)' : 'url(#variableGradient)')
                .attr('stroke', d => d.type === 'theory' ? '#60a5fa' : '#34d399').attr('stroke-width', 2);
            
            node.append('text').text(d => d.type === 'theory' ? d.id.split('(')[0].trim() : formatVariableName(d.id))
                .attr('font-size', d => d.type === 'theory' ? '9px' : '8px').attr('fill', '#e0e6ed')
                .attr('text-anchor', 'middle').attr('dy', d => d.size + 12);
            
            node.on('click', function(event, d) {
                if (d.type === 'variable') selectVariable(d.id);
                else selectTheory(d.id);
            });
            
            const tooltip = d3.select('body').append('div').attr('class', 'tooltip').style('opacity', 0);
            node.on('mouseover', function(event, d) {
                tooltip.transition().duration(200).style('opacity', 0.9);
                tooltip.html('<strong>' + d.id + '</strong><br/>类型: ' + (d.type === 'theory' ? '理论' : '变量') + '<br/>论文数: ' + d.papers)
                    .style('left', (event.pageX + 10) + 'px').style('top', (event.pageY - 28) + 'px');
            }).on('mouseout', function() { tooltip.transition().duration(500).style('opacity', 0); });
            
            simulation.on('tick', () => {
                link.attr('x1', d => d.source.x).attr('y1', d => d.source.y).attr('x2', d => d.target.x).attr('y2', d => d.target.y);
                node.attr('transform', d => 'translate(' + d.x + ',' + d.y + ')');
            });
            
            function dragstarted(event, d) { if (!event.active) simulation.alphaTarget(0.3).restart(); d.fx = d.x; d.fy = d.y; }
            function dragged(event, d) { d.fx = event.x; d.fy = event.y; }
            function dragended(event, d) { if (!event.active) simulation.alphaTarget(0); d.fx = null; d.fy = null; }
        }
        
        document.getElementById('variable-search').addEventListener('input', function(e) {
            const search = e.target.value.toLowerCase();
            document.querySelectorAll('.variable-item').forEach(item => {
                const name = item.dataset.variable ? item.dataset.variable.toLowerCase() : '';
                item.style.display = name.includes(search) ? 'flex' : 'none';
            });
        });
        
        document.getElementById('total-theories').textContent = Object.keys(dbData.theories).length;
        document.getElementById('total-variables').textContent = Object.keys(dbData.variables).length;
        populateVariableList();
        createNetworkVisualization();
    </script>
</body>
</html>'''

# Write the file
with open('standalone.html', 'w', encoding='utf-8') as f:
    f.write(html)

# Also copy to canvas
import shutil
shutil.copy('standalone.html', r'C:\Users\Administrator\.openclaw\canvas\documents\theory-db\index.html')

print(f'Done! Generated {len(html)} bytes')
print('Files:')
print('  - standalone.html (in workspace)')
print('  - canvas/documents/theory-db/index.html')
