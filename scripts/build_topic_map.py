#!/usr/bin/env python3
"""Build topic map visualization"""
import json

with open('topic_map_db.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

summary = data['summary']
topics = summary['topics']
theories = summary['theories']
methods = summary['methods']
samples = summary['samples']
theory_topic = summary['theory_topic']

# Sort topics by total
sorted_topics = sorted(topics.items(), key=lambda x: x[1]['total'], reverse=True)
sorted_theories = sorted(theories.items(), key=lambda x: x[1]['total'], reverse=True)
sorted_methods = sorted(methods.items(), key=lambda x: x[1]['total'], reverse=True)
sorted_samples = sorted(samples.items(), key=lambda x: x[1]['total'], reverse=True)

# Chinese descriptions
TOPIC_ZH = {
    "Platform/Ecosystem": "平台/生态系统", "ERP": "企业资源规划", "Social Media": "社交媒体",
    "Innovation": "创新", "User Behavior": "用户行为", "AI/ML": "人工智能/机器学习",
    "Cybersecurity": "网络安全", "IT Strategy": "IT战略", "IT Governance": "IT治理",
    "Mobile": "移动技术", "Digital Transformation": "数字化转型", "Gamification": "游戏化",
    "Analytics/Big Data": "大数据/分析", "E-Commerce": "电子商务", "IT Outsourcing": "IT外包",
    "IS Development": "系统开发", "Blockchain": "区块链", "Knowledge Mgmt": "知识管理",
    "Sharing Economy": "共享经济", "IS Ethics/AI Ethics": "IS/AI伦理", "Cloud": "云计算",
    "FinTech": "金融科技", "Virtual Team": "虚拟团队", "Health IT": "医疗IT", "IT Value": "IT价值",
}

THEORY_ZH = {
    "TAM": "技术接受模型", "UTAUT": "统一技术接受理论", "TTF": "任务技术匹配",
    "ECM": "期望确认模型", "D&M IS Success": "IS成功模型", "SCT": "社会认知理论",
    "TPB": "计划行为理论", "DOI": "创新扩散理论", "PMT": "保护动机理论",
    "U&G": "使用与满足", "SET": "社会交换理论", "Institutional": "制度理论",
    "RBV": "资源基础观", "TCE": "交易成本理论", "Agency": "代理理论",
    "Signaling": "信号理论", "ELM": "精细加工可能性", "CLT": "认知负荷理论",
    "Flow": "心流理论", "Trust": "信任理论", "S-O-R": "刺激-有机体-反应",
    "Media Richness": "媒介丰富度", "Social Presence": "社会临场感", "Justice": "公平理论",
}

METHOD_ZH = {
    "Survey/SEM": "问卷/结构方程", "Experiment": "实验研究", "Archival Data": "档案数据",
    "Case/Interview": "案例/访谈", "Text Mining/ML": "文本挖掘/机器学习",
    "Simulation": "仿真模拟", "Meta-Analysis": "元分析", "Content Analysis": "内容分析",
    "Econometrics": "计量经济学", "Design Science": "设计科学",
}

# Generate trend indicators
def get_trend(by_year):
    if not by_year:
        return "➡️", "#94a3b8"
    recent = sum(by_year.get(str(y), 0) for y in [2023, 2024, 2025])
    older = sum(by_year.get(str(y), 0) for y in [2015, 2016, 2017])
    if older == 0:
        return "🆕", "#a78bfa"
    ratio = recent / older if older > 0 else 999
    if ratio > 1.8:
        return "🔥", "#ef4444"
    elif ratio > 1.2:
        return "📈", "#22c55e"
    elif ratio < 0.5:
        return "📉", "#f97316"
    elif ratio < 0.8:
        return "↘️", "#eab308"
    else:
        return "➡️", "#94a3b8"

# Build gap matrix
explored = set(theory_topic.keys())
gaps = []
for theory in theories:
    for topic in topics:
        key = theory + "|" + topic
        if key not in explored:
            gaps.append(key)

# Years for trend
years = list(range(2015, 2026))

html = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>顶刊选题地图 - MISQ/ISR/JMIS/JAIS (2015-2025)</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Microsoft YaHei',sans-serif;background:#0a0e1a;color:#e2e8f0;min-height:100vh}
.hdr{text-align:center;padding:28px 20px 18px;background:linear-gradient(180deg,rgba(99,102,241,.1),transparent)}
.hdr h1{font-size:2.2rem;background:linear-gradient(90deg,#f472b6,#a78bfa,#60a5fa);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.hdr .sub{color:#64748b;font-size:.9rem;margin-top:5px}
.stats{display:flex;justify-content:center;gap:24px;margin-top:14px;flex-wrap:wrap}
.stats .i{text-align:center;background:rgba(255,255,255,.04);padding:10px 18px;border-radius:10px}
.stats .v{font-size:1.4rem;font-weight:700;color:#a78bfa}
.stats .l{font-size:.72rem;color:#475569}
.tabs{display:flex;justify-content:center;gap:8px;margin:20px 0 16px;flex-wrap:wrap}
.tab{padding:8px 20px;border-radius:20px;border:1px solid rgba(255,255,255,.1);background:transparent;color:#94a3b8;cursor:pointer;font-size:.88rem;transition:all .15s}
.tab:hover,.tab.on{background:rgba(167,139,250,.2);border-color:#a78bfa;color:#e2e8f0}
.panel{max-width:1400px;margin:0 auto;padding:0 16px 20px}
.view{display:none}.view.on{display:block}
/* Heatmap */
.heatmap{overflow-x:auto}
.hm-table{border-collapse:separate;border-spacing:2px}
.hm-table th{padding:6px 10px;font-size:.78rem;color:#94a3b8;text-align:left;white-space:nowrap;position:sticky;background:#0a0e1a}
.hm-table td{padding:6px 10px;font-size:.78rem;text-align:center;border-radius:4px;cursor:pointer;transition:all .12s;white-space:nowrap}
.hm-table td:hover{filter:brightness(1.3);transform:scale(1.05)}
.hm-table .row-h{position:sticky;left:0;background:#0a0e1a;text-align:left;font-weight:500;z-index:2}
/* Cards */
.card-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:12px}
.card{background:rgba(30,41,59,.6);border-radius:12px;padding:16px;border:1px solid rgba(255,255,255,.06);transition:all .15s}
.card:hover{border-color:rgba(167,139,250,.3);background:rgba(30,41,59,.8)}
.card h3{font-size:1rem;color:#f1f5f9;margin-bottom:4px;display:flex;align-items:center;gap:8px}
.card .zh{font-size:.82rem;color:#94a3b8;margin-bottom:8px}
.card .bar{height:6px;background:rgba(255,255,255,.06);border-radius:3px;margin:4px 0;overflow:hidden}
.card .bar-fill{height:100%;border-radius:3px;transition:width .3s}
.card .meta{font-size:.78rem;color:#64748b;margin-top:6px}
.badge{display:inline-block;padding:1px 6px;border-radius:6px;font-size:.7rem;font-weight:500}
.badge.rise{background:rgba(239,68,68,.2);color:#ef4444}
.badge.up{background:rgba(34,197,94,.2);color:#22c55e}
.badge.down{background:rgba(249,115,22,.2);color:#f97316}
.badge.stable{background:rgba(148,163,184,.2);color:#94a3b8}
.badge.new{background:rgba(167,139,250,.2);color:#a78bfa}
/* Gap list */
.gap-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:10px}
.gap-item{background:rgba(167,139,250,.08);border-radius:10px;padding:12px;border-left:3px solid #a78bfa}
.gap-item .t{font-weight:600;color:#c4b5fd;font-size:.9rem}
.gap-item .tp{color:#94a3b8;font-size:.82rem}
.gap-item .score{font-size:.72rem;color:#64748b;margin-top:4px}
/* Method/Sample bars */
.bar-list .row{display:flex;align-items:center;gap:10px;margin:6px 0}
.bar-list .label{width:140px;font-size:.82rem;text-align:right;color:#94a3b8}
.bar-list .bar-bg{flex:1;height:22px;background:rgba(255,255,255,.04);border-radius:4px;overflow:hidden;position:relative}
.bar-list .bar-fg{height:100%;border-radius:4px;display:flex;align-items:center;padding-left:8px;font-size:.72rem;color:#fff;transition:width .4s}
/* Tooltip */
.tip{position:fixed;background:rgba(15,23,42,.95);border:1px solid rgba(255,255,255,.15);border-radius:8px;padding:8px 12px;font-size:.8rem;pointer-events:none;z-index:999;opacity:0;transition:opacity .12s;max-width:300px}
@media(max-width:900px){.stats{gap:12px}.card-grid{grid-template-columns:1fr}}
</style>
</head>
<body>
<div class="hdr">
<h1>🗺️ 顶刊选题地图</h1>
<div class="sub">MISQ · ISR · JMIS · JAIS ｜ 2015–2025 ｜ ''' + str(data['metadata']['total_papers']) + '''篇论文全景分析</div>
<div class="stats">
<div class="i"><div class="v">''' + str(data['metadata']['total_papers']) + '''</div><div class="l">论文总量</div></div>
<div class="i"><div class="v">''' + str(len(topics)) + '''</div><div class="l">研究领域</div></div>
<div class="i"><div class="v">''' + str(len(theories)) + '''</div><div class="l">理论框架</div></div>
<div class="i"><div class="v">''' + str(len(gaps)) + '''</div><div class="l">选题空白</div></div>
</div>
</div>
<div class="tabs">
<button class="tab on" onclick="show('heatmap')">📊 领域热力图</button>
<button class="tab" onclick="show('trends')">📈 趋势变化</button>
<button class="tab" onclick="show('methods')">🔬 研究方法</button>
<button class="tab" onclick="show('gaps')">🎯 选题机会</button>
</div>
<div class="panel">
<div class="view on" id="heatmap">
<h2 style="font-size:1rem;margin-bottom:12px;color:#94a3b8">领域×年份 热力图（颜色越深=论文越多）</h2>
<div class="heatmap" id="hm"></div>
</div>
<div class="view" id="trends">
<h2 style="font-size:1rem;margin-bottom:12px;color:#94a3b8">各领域发展趋势</h2>
<div class="card-grid" id="trend-cards"></div>
</div>
<div class="view" id="methods">
<h2 style="font-size:1rem;margin-bottom:12px;color:#94a3b8">研究方法分布</h2>
<div class="bar-list" id="method-bars"></div>
<h2 style="font-size:1rem;margin:20px 0 12px;color:#94a3b8">样本类型分布</h2>
<div class="bar-list" id="sample-bars"></div>
</div>
<div class="view" id="gaps">
<h2 style="font-size:1rem;margin-bottom:12px;color:#94a3b8">未被探索的理论×领域组合（选题机会）</h2>
<div class="gap-grid" id="gap-list"></div>
</div>
</div>
<div class="tip" id="tip"></div>
<script>
const topics=''' + json.dumps({t: {"total": s["total"], "by_year": s.get("by_year", {}), "zh": TOPIC_ZH.get(t, t)} for t, s in sorted_topics}, ensure_ascii=False) + ''';
const theories=''' + json.dumps({t: {"total": s["total"], "zh": THEORY_ZH.get(t, t)} for t, s in sorted_theories}, ensure_ascii=False) + ''';
const methods=''' + json.dumps({t: {"total": s["total"], "zh": METHOD_ZH.get(t, t)} for t, s in sorted_methods}, ensure_ascii=False) + ''';
const samples=''' + json.dumps({t: {"total": s["total"]} for t, s in sorted_samples}, ensure_ascii=False) + ''';
const years=[2015,2016,2017,2018,2019,2020,2021,2022,2023,2024,2025];

function show(id){
  document.querySelectorAll('.view').forEach(v=>v.classList.remove('on'));
  document.querySelectorAll('.tab').forEach(t=>t.classList.remove('on'));
  document.getElementById(id).classList.add('on');
  event.target.classList.add('on');
}

// Heatmap
(function(){
  let h='<table class="hm-table"><tr><th>领域</th>';
  years.forEach(y=>h+='<th>'+y+'</th>');
  h+='<th>总计</th><th>趋势</th></tr>';
  const maxVal=Math.max(...Object.values(topics).flatMap(t=>Object.values(t.by_year).map(Number)));
  for(const[name,d] of Object.entries(topics)){
    h+='<tr><td class="row-h">'+(d.zh||name)+'</td>';
    years.forEach(y=>{
      const v=d.by_year[String(y)]||0;
      const intensity=v/maxVal;
      const r=Math.round(99+intensity*156);
      const g=Math.round(102+intensity*50);
      const b=Math.round(241-intensity*100);
      const bg=v>0?'rgba('+r+','+g+','+b+','+(0.2+intensity*0.7)+')':'rgba(255,255,255,.02)';
      h+='<td style="background:'+bg+';color:'+(v>0?'#e2e8f0':'#334155')+'">'+v+'</td>';
    });
    const by=d.by_year;
    const recent=(by['2023']||0)+(by['2024']||0)+(by['2025']||0);
    const older=(by['2015']||0)+(by['2016']||0)+(by['2017']||0);
    let trend,cls;
    if(older===0){trend='🆕 新兴';cls='new';}
    else if(recent>older*1.8){trend='🔥 爆发';cls='rise';}
    else if(recent>older*1.2){trend='📈 上升';cls='up';}
    else if(recent<older*0.5){trend='📉 下降';cls='down';}
    else{trend='➡️ 稳定';cls='stable';}
    h+='<td style="font-weight:600">'+d.total+'</td><td><span class="badge '+cls+'">'+trend+'</span></td></tr>';
  }
  h+='</table>';
  document.getElementById('hm').innerHTML=h;
})();

// Trend cards
(function(){
  let h='';
  for(const[name,d] of Object.entries(topics)){
    const by=d.by_year;
    const recent=(by['2023']||0)+(by['2024']||0)+(by['2025']||0);
    const older=(by['2015']||0)+(by['2016']||0)+(by['2017']||0);
    let trend,cls,color;
    if(older===0){trend='🆕 新兴领域';cls='new';color='#a78bfa';}
    else if(recent>older*1.8){trend='🔥 爆发增长';cls='rise';color='#ef4444';}
    else if(recent>older*1.2){trend='📈 持续上升';cls='up';color='#22c55e';}
    else if(recent<older*0.5){trend='📉 明显下降';cls='down';color='#f97316';}
    else if(recent<older*0.8){trend='↘️ 略有下降';cls='down';color='#eab308';}
    else{trend='➡️ 保持稳定';cls='stable';color='#94a3b8';}
    
    const sparkW=200,sparkH=40;
    const maxV=Math.max(...Object.values(by).map(Number),1);
    let spark='<svg width="'+sparkW+'" height="'+sparkH+'" style="margin-top:8px">';
    let pts=[];
    years.forEach((y,i)=>{
      const v=by[String(y)]||0;
      const x=i/(years.length-1)*sparkW;
      const y2=sparkH-v/maxV*(sparkH-4)-2;
      pts.push(x+','+y2);
    });
    spark+='<polyline points="'+pts.join(' ')+'" fill="none" stroke="'+color+'" stroke-width="2" opacity="0.7"/>';
    spark+='</svg>';
    
    h+='<div class="card"><h3>'+name+' <span class="badge '+cls+'">'+trend+'</span></h3>';
    h+='<div class="zh">'+(d.zh||name)+'</div>';
    h+='<div class="bar"><div class="bar-fill" style="width:'+Math.min(100,d.total/800*100)+'%;background:'+color+'"></div></div>';
    h+='<div class="meta">共 '+d.total+' 篇 ｜ 近3年 '+recent+' 篇 ｜ 早期 '+older+' 篇</div>';
    h+=spark+'</div>';
  }
  document.getElementById('trend-cards').innerHTML=h;
})();

// Methods
(function(){
  let h='';
  const maxM=Math.max(...Object.values(methods).map(d=>d.total));
  const colors=['#6366f1','#8b5cf6','#a78bfa','#c084fc','#e879f9','#f472b6','#fb7185','#f97316','#eab308','#22c55e'];
  let i=0;
  for(const[name,d] of Object.entries(methods)){
    const pct=(d.total/''' + str(data['metadata']['total_papers']) + '''*100).toFixed(1);
    h+='<div class="row"><div class="label">'+(d.zh||name)+'</div><div class="bar-bg"><div class="bar-fg" style="width:'+d.total/maxM*100+'%;background:'+colors[i%colors.length]+'">'+d.total+' ('+pct+'%)</div></div></div>';
    i++;
  }
  document.getElementById('method-bars').innerHTML=h;
  
  h='';
  const maxS=Math.max(...Object.values(samples).map(d=>d.total));
  i=0;
  for(const[name,d] of Object.entries(samples)){
    h+='<div class="row"><div class="label">'+name+'</div><div class="bar-bg"><div class="bar-fg" style="width:'+d.total/maxS*100+'%;background:'+colors[i%colors.length]+'">'+d.total+'</div></div></div>';
    i++;
  }
  document.getElementById('sample-bars').innerHTML=h;
})();

// Gaps
(function(){
  const gapData=''' + json.dumps(gaps, ensure_ascii=False) + ''';
  const topicPop=''' + json.dumps({t: s["total"] for t, s in sorted_topics}, ensure_ascii=False) + ''';
  const theoryPop=''' + json.dumps({t: s["total"] for t, s in sorted_theories}, ensure_ascii=False) + ''';
  
  let scored=gapData.map(k=>{
    const[th,tp]=k.split('|');
    return{k,th,tp,score:(topicPop[tp]||0)+(theoryPop[th]||0)};
  });
  scored.sort((a,b)=>b.score-a.score);
  
  let h='';
  scored.slice(0,40).forEach(g=>{
    const thZh=''' + json.dumps(THEORY_ZH, ensure_ascii=False) + ''';
    const tpZh=''' + json.dumps(TOPIC_ZH, ensure_ascii=False) + ''';
    h+='<div class="gap-item"><div class="t">'+(thZh[g.th]||g.th)+'</div><div class="tp">× '+(tpZh[g.tp]||g.tp)+'</div><div class="score">理论热度: '+(theoryPop[g.th]||0)+' ｜ 领域热度: '+(topicPop[g.tp]||0)+'</div></div>';
  });
  document.getElementById('gap-list').innerHTML=h;
})();
</script>
</body>
</html>'''

with open('topic_map.html', 'w', encoding='utf-8') as f:
    f.write(html)

import shutil
shutil.copy('topic_map.html', r'C:\Users\Administrator\.openclaw\canvas\documents\theory-db\topic_map.html')
shutil.copy('topic_map.html', r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\选题地图.html')
print(f'Done! {len(html)} bytes')
