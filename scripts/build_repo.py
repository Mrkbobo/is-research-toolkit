#!/usr/bin/env python3
"""Build Research Topic Repository"""

html = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>研究选题仓库</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Microsoft YaHei',sans-serif;background:#0f172a;color:#e2e8f0;min-height:100vh}
.hdr{text-align:center;padding:20px;background:linear-gradient(180deg,rgba(167,139,250,.08),transparent)}
.hdr h1{font-size:1.8rem;background:linear-gradient(90deg,#a78bfa,#f472b6,#60a5fa);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.hdr .sub{color:#64748b;font-size:.85rem;margin-top:4px}
.top-bar{display:flex;gap:8px;padding:0 16px 8px;max-width:1200px;margin:0 auto;flex-wrap:wrap;align-items:center}
.search{flex:1;min-width:200px;padding:7px 12px;border-radius:8px;border:1px solid rgba(255,255,255,.08);background:rgba(15,23,42,.6);color:#e2e8f0;font-size:.85rem}
.search:focus{outline:none;border-color:#a78bfa}
.tabs{display:flex;gap:6px}
.tab{padding:6px 14px;border-radius:16px;border:1px solid rgba(255,255,255,.1);background:transparent;color:#94a3b8;cursor:pointer;font-size:.78rem;transition:all .12s}
.tab:hover,.tab.on{background:rgba(167,139,250,.15);border-color:#a78bfa;color:#e2e8f0}
.tab .cnt{font-size:.65rem;background:rgba(255,255,255,.08);padding:0 5px;border-radius:8px;margin-left:4px}
.layout{display:grid;grid-template-columns:1fr 360px;gap:16px;padding:0 16px 16px;max-width:1200px;margin:0 auto}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:10px;align-content:start;max-height:72vh;overflow-y:auto}
.card{background:rgba(30,41,59,.6);border-radius:10px;padding:14px;border:1px solid rgba(255,255,255,.05);cursor:pointer;transition:all .12s;position:relative}
.card:hover{border-color:rgba(167,139,250,.25);background:rgba(30,41,59,.8)}
.card.sel{border-color:#a78bfa;background:rgba(167,139,250,.08)}
.card h3{font-size:.88rem;color:#f1f5f9;margin-bottom:6px;padding-right:24px}
.card .body{font-size:.78rem;color:#94a3b8;line-height:1.5;margin-bottom:8px}
.card .meta{display:flex;gap:8px;flex-wrap:wrap;font-size:.68rem;color:#64748b}
.card .tag{padding:1px 7px;border-radius:8px;font-size:.66rem}
.card .star{position:absolute;top:10px;right:10px;cursor:pointer;font-size:1rem;opacity:.4}
.card .star:hover,.card .star.on{opacity:1}
.priority{position:absolute;top:10px;left:10px;width:8px;height:8px;border-radius:50%}
.p1{background:#ef4444}.p2{background:#f59e0b}.p3{background:#64748b}
.cat-ins{border-left:3px solid #a78bfa}
.cat-que{border-left:3px solid #60a5fa}
.cat-var{border-left:3px solid #34d399}
.cat-the{border-left:3px solid #f472b6}
.tag-ins{background:rgba(167,139,250,.15);color:#c4b5fd}
.tag-que{background:rgba(96,165,250,.15);color:#93c5fd}
.tag-var{background:rgba(52,211,153,.15);color:#6ee7b7}
.tag-the{background:rgba(244,114,182,.15);color:#f9a8d4}
.tag-custom{background:rgba(148,163,184,.12);color:#94a3b8}
.sidebar{background:rgba(30,41,59,.6);border-radius:12px;padding:16px;border:1px solid rgba(255,255,255,.05)}
.sidebar h2{font-size:.88rem;color:#94a3b8;margin-bottom:12px;padding-bottom:8px;border-bottom:1px solid rgba(255,255,255,.05)}
.f label{display:block;font-size:.7rem;color:#64748b;margin:8px 0 2px}
.f input,.f textarea,.f select{width:100%;padding:6px 10px;border-radius:6px;border:1px solid rgba(255,255,255,.08);background:rgba(15,23,42,.7);color:#e2e8f0;font-size:.82rem;font-family:inherit}
.f textarea{min-height:100px;resize:vertical}
.f input:focus,.f textarea:focus{outline:none;border-color:#a78bfa}
.btn{padding:7px 14px;border-radius:6px;border:none;cursor:pointer;font-size:.78rem;font-weight:500}
.btn-p{background:#7c3aed;color:#fff}.btn-p:hover{background:#6d28d9}
.btn-d{background:rgba(239,68,68,.12);color:#fca5a5;border:1px solid rgba(239,68,68,.2)}
.btn-e{background:rgba(96,165,250,.12);color:#93c5fd;border:1px solid rgba(96,165,250,.2)}
.btn-s{background:rgba(255,255,255,.05);color:#94a3b8;border:1px solid rgba(255,255,255,.08)}
.actions{display:flex;gap:6px;margin-top:12px;flex-wrap:wrap}
.links{margin-top:10px}
.link-item{padding:5px 8px;margin:2px 0;background:rgba(255,255,255,.03);border-radius:5px;font-size:.75rem;display:flex;justify-content:space-between;align-items:center}
.link-item .remove{cursor:pointer;color:#fca5a5;font-size:.7rem}
.empty{text-align:center;padding:40px;color:#475569;font-size:.82rem}
.stats{display:flex;gap:14px;margin:10px 0}
.stat{text-align:center}.stat .v{font-size:1.2rem;font-weight:700;color:#a78bfa}.stat .l{font-size:.65rem;color:#475569}
::-webkit-scrollbar{width:5px}::-webkit-scrollbar-thumb{background:rgba(100,116,139,.3)}
@media(max-width:800px){.layout{grid-template-columns:1fr}}
</style>
</head>
<body>
<div class="hdr">
<h1>&#x1F3E2; 研究选题仓库</h1>
<div class="sub">灵感 · 问题 · 变量 · 理论 — 永远不缺选题</div>
</div>
<div class="top-bar">
<input class="search" id="search" placeholder="搜索灵感、问题、变量、理论..." oninput="render()">
<div class="tabs">
<button class="tab on" onclick="filterCat(this,'all')">全部<span class="cnt" id="cAll">0</span></button>
<button class="tab" onclick="filterCat(this,'inspiration')">&#x1F4A1;灵感<span class="cnt" id="cInsp">0</span></button>
<button class="tab" onclick="filterCat(this,'question')">&#x2753;问题<span class="cnt" id="cQues">0</span></button>
<button class="tab" onclick="filterCat(this,'variable')">&#x152E;变量<span class="cnt" id="cVari">0</span></button>
<button class="tab" onclick="filterCat(this,'theory')">&#x1F4D6;理论<span class="cnt" id="cTheo">0</span></button>
</div>
</div>
<div class="layout">
<div>
<div class="stats">
<div class="stat"><div class="v" id="total">0</div><div class="l">总数</div></div>
<div class="stat"><div class="v" id="starred">0</div><div class="l">标星</div></div>
<div class="stat"><div class="v" id="linked">0</div><div class="l">已关联</div></div>
</div>
<div class="grid" id="grid"></div>
</div>
<div class="sidebar">
<h2 id="formTitle">➕ 新增条目</h2>
<div class="f">
<label>标题</label>
<input id="title" placeholder="一句话描述">
<label>类型</label>
<select id="cat">
<option value="inspiration">&#x1F4A1; 灵感</option>
<option value="question">&#x2753; 问题</option>
<option value="variable">&#x152E; 变量</option>
<option value="theory">&#x1F4D6; 理论</option>
</select>
<label>详细内容</label>
<textarea id="content" placeholder="展开描述你的想法..."></textarea>
<label>标签（逗号分隔）</label>
<input id="tags" placeholder="例：AI信任, 博士论文, MISQ">
<label>优先级</label>
<select id="priority">
<option value="3">&#x26AB; 普通</option>
<option value="2">&#x1F7E1; 重要</option>
<option value="1">&#x1F534; 关键</option>
</select>
<label>关联条目</label>
<div id="linkArea"><div class="empty" style="padding:10px">选中左侧卡片后可关联</div></div>
<div class="actions">
<button class="btn btn-p" onclick="save()">&#x1F4BE; 保存</button>
<button class="btn btn-s" onclick="clearForm()">清空</button>
<button class="btn btn-e" onclick="exportAll()">&#x1F4E5; 导出</button>
</div>
</div>
</div>
</div>
<script>
var data=JSON.parse(localStorage.getItem('topic_repo')||'[]');
var catFilter='all',selIdx=null,editing=null;
var catNames={inspiration:'灵感',question:'问题',variable:'变量',theory:'理论'};
var catCls={inspiration:'cat-ins',question:'cat-que',variable:'cat-var',theory:'cat-the'};
var catTagCls={inspiration:'tag-ins',question:'tag-que',variable:'tag-var',theory:'tag-the'};

function save(){
  var t=document.getElementById('title').value.trim();
  var cat=document.getElementById('cat').value;
  var c=document.getElementById('content').value.trim();
  var tags=document.getElementById('tags').value.trim().split(/[,，]/).filter(function(x){return x.trim();});
  var pri=document.getElementById('priority').value;
  if(!t){alert('请输入标题');return;}
  
  var item={id:Date.now(),title:t,category:cat,content:c,tags:tags,priority:pri,starred:false,links:[],date:new Date().toISOString()};
  
  if(editing!==null){
    item.id=data[editing].id;
    item.starred=data[editing].starred;
    item.links=data[editing].links||[];
    item.date=data[editing].date;
    data[editing]=item;
    editing=null;
  }else{
    // Link to selected if any
    if(selIdx!==null){
      item.links=[data[selIdx].id];
      if(!data[selIdx].links)data[selIdx].links=[];
      if(data[selIdx].links.indexOf(item.id)<0)data[selIdx].links.push(item.id);
    }
    data.unshift(item);
  }
  localStorage.setItem('topic_repo',JSON.stringify(data));
  clearForm();render();
}

function clearForm(){
  document.getElementById('title').value='';
  document.getElementById('content').value='';
  document.getElementById('tags').value='';
  document.getElementById('priority').value='3';
  document.getElementById('cat').value='inspiration';
  document.getElementById('formTitle').textContent='➕ 新增条目';
  document.getElementById('linkArea').innerHTML='<div class="empty" style="padding:10px">选中左侧卡片后可关联</div>';
  editing=null;
}

function render(){
  var q=document.getElementById('search').value.toLowerCase();
  var grid=document.getElementById('grid');
  
  var filtered=data.filter(function(d){
    if(catFilter!=='all'&&d.category!==catFilter)return false;
    if(q&&!((d.title+d.content+(d.tags||[]).join(' ')).toLowerCase().includes(q)))return false;
    return true;
  });
  
  // Sort: starred first, then by priority, then by date
  filtered.sort(function(a,b){
    if(a.starred!==b.starred)return b.starred?1:-1;
    if(a.priority!==b.priority)return a.priority-b.priority;
    return new Date(b.date)-new Date(a.date);
  });
  
  if(!filtered.length){grid.innerHTML='<div class="empty">暂无条目<br>在右侧填写后保存</div>';updateStats();return;}
  
  grid.innerHTML=filtered.map(function(d){
    var realIdx=data.indexOf(d);
    var cls=catCls[d.category]||'';
    var tagCls=catTagCls[d.category]||'tag-custom';
    var priCls='p'+d.priority;
    var tagsHtml=(d.tags||[]).map(function(t){return '<span class="tag '+tagCls+'">'+t.trim()+'</span>';}).join('');
    var linkedCount=(d.links||[]).length;
    var linkedHtml=linkedCount?'<span>&#x1F517;'+linkedCount+'</span>':'';
    return '<div class="card '+cls+(selIdx===realIdx?' sel':'')+'" onclick="select('+realIdx+')">'+
      '<div class="priority '+priCls+'"></div>'+
      '<span class="star '+(d.starred?'on':'')+'" onclick="event.stopPropagation();toggleStar('+realIdx+')">&#x2B50;</span>'+
      '<h3>'+d.title+'</h3>'+
      '<div class="body">'+d.content.substring(0,100)+(d.content.length>100?'...':'')+'</div>'+
      '<div class="meta">'+linkedHtml+'<span>'+new Date(d.date).toLocaleDateString('zh-CN')+'</span></div>'+
      '<div style="margin-top:6px">'+tagsHtml+'</div>'+
    '</div>';
  }).join('');
  updateStats();
}

function select(idx){
  selIdx=idx;
  var d=data[idx];if(!d)return;
  editing=idx;
  document.getElementById('title').value=d.title;
  document.getElementById('cat').value=d.category;
  document.getElementById('content').value=d.content;
  document.getElementById('tags').value=(d.tags||[]).join(', ');
  document.getElementById('priority').value=d.priority;
  document.getElementById('formTitle').textContent='✏️ 编辑条目';
  
  // Show linked items
  var links=(d.links||[]).map(function(lid){
    var linked=data.find(function(x){return x.id===lid;});
    if(!linked)return '';
    return '<div class="link-item"><span>'+linked.title+'</span><span class="remove" onclick="removeLink('+idx+','+lid+')">&times;</span></div>';
  }).filter(Boolean).join('');
  document.getElementById('linkArea').innerHTML=links||'<div class="empty" style="padding:10px">无关联条目<br>新增时会自动关联当前选中</div>';
  
  render();
}

function removeLink(idx,lid){
  data[idx].links=(data[idx].links||[]).filter(function(x){return x!==lid;});
  localStorage.setItem('topic_repo',JSON.stringify(data));
  select(idx);
}

function toggleStar(idx){
  data[idx].starred=!data[idx].starred;
  localStorage.setItem('topic_repo',JSON.stringify(data));
  render();
}

function filterCat(btn,cat){
  document.querySelectorAll('.tab').forEach(function(b){b.classList.remove('on');});
  btn.classList.add('on');
  catFilter=cat;render();
}

function updateStats(){
  document.getElementById('total').textContent=data.length;
  document.getElementById('starred').textContent=data.filter(function(d){return d.starred;}).length;
  document.getElementById('linked').textContent=data.filter(function(d){return(d.links||[]).length;}).length;
  document.getElementById('cAll').textContent=data.length;
  document.getElementById('cInsp').textContent=data.filter(function(d){return d.category==='inspiration';}).length;
  document.getElementById('cQues').textContent=data.filter(function(d){return d.category==='question';}).length;
  document.getElementById('cVari').textContent=data.filter(function(d){return d.category==='variable';}).length;
  document.getElementById('cTheo').textContent=data.filter(function(d){return d.category==='theory';}).length;
}

function exportAll(){
  var txt='研究选题仓库导出 - '+new Date().toLocaleDateString('zh-CN')+'\\n'+'='.repeat(50)+'\\n\\n';
  ['inspiration','question','variable','theory'].forEach(function(cat){
    var items=data.filter(function(d){return d.category===cat;});
    if(!items.length)return;
    txt+='【'+catNames[cat]+'】('+items.length+')\\n'+'-'.repeat(30)+'\\n';
    items.forEach(function(d,i){
      txt+=(d.starred?'* ':'')+'['+(i+1)+'] '+d.title+'\\n';
      if(d.content)txt+='  '+d.content.replace(/\\n/g,'\\n  ')+'\\n';
      if(d.tags&&d.tags.length)txt+='  标签: '+d.tags.join(', ')+'\\n';
      txt+='  时间: '+new Date(d.date).toLocaleDateString('zh-CN')+'\\n';
      if(d.links&&d.links.length){
        var linkNames=d.links.map(function(lid){var f=data.find(function(x){return x.id===lid;});return f?f.title:'?';});
        txt+='  关联: '+linkNames.join(', ')+'\\n';
      }
      txt+='\\n';
    });
    txt+='\\n';
  });
  var blob=new Blob([txt],{type:'text/plain;charset=utf-8'});
  var a=document.createElement('a');a.download='topic_repo_'+new Date().toISOString().slice(0,10)+'.txt';a.href=URL.createObjectURL(blob);a.click();
}

render();
</script>
</body>
</html>'''

with open(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\topic_repo.html', 'w', encoding='utf-8') as f:
    f.write(html)

import shutil
shutil.copy(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\topic_repo.html', r'C:\Users\Administrator\.openclaw\canvas\documents\theory-db\topic_repo.html')
print(f'Done! {len(html)} bytes')
