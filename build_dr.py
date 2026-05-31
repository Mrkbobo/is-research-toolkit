#!/usr/bin/env python3
"""Build Decision Recorder - local storage based"""

html = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>决策记录器</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Microsoft YaHei',sans-serif;background:#0f172a;color:#e2e8f0;min-height:100vh}
.hdr{text-align:center;padding:20px;background:linear-gradient(180deg,rgba(52,211,153,.08),transparent)}
.hdr h1{font-size:1.8rem;background:linear-gradient(90deg,#34d399,#60a5fa);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.hdr .sub{color:#64748b;font-size:.85rem;margin-top:4px}
.layout{display:grid;grid-template-columns:340px 1fr;gap:16px;padding:16px;max-width:1200px;margin:0 auto}
.panel{background:rgba(30,41,59,.6);border-radius:12px;padding:16px;border:1px solid rgba(255,255,255,.06)}
.panel h2{font-size:.9rem;color:#94a3b8;margin-bottom:12px;padding-bottom:8px;border-bottom:1px solid rgba(255,255,255,.06)}
.f label{display:block;font-size:.72rem;color:#64748b;margin:8px 0 3px}
.f input,.f textarea,.f select{width:100%;padding:6px 10px;border-radius:6px;border:1px solid rgba(255,255,255,.1);background:rgba(15,23,42,.7);color:#e2e8f0;font-size:.82rem;font-family:inherit}
.f textarea{min-height:80px;resize:vertical}
.f input:focus,.f textarea:focus,.f select:focus{outline:none;border-color:#34d399}
.btn{padding:8px 16px;border-radius:6px;border:none;cursor:pointer;font-size:.82rem;font-weight:500;transition:all .12s}
.btn-p{background:#059669;color:#fff}.btn-p:hover{background:#047857}
.btn-d{background:rgba(239,68,68,.15);color:#fca5a5;border:1px solid rgba(239,68,68,.2)}.btn-d:hover{background:rgba(239,68,68,.25)}
.btn-e{background:rgba(96,165,250,.15);color:#93c5fd;border:1px solid rgba(96,165,250,.2)}.btn-e:hover{background:rgba(96,165,250,.25)}
.actions{display:flex;gap:8px;margin-top:12px}
.list{max-height:75vh;overflow-y:auto}
.card{background:rgba(20,27,45,.7);border-radius:10px;padding:14px;margin-bottom:10px;border-left:3px solid #34d399;transition:all .12s;cursor:pointer}
.card:hover{background:rgba(20,27,45,.9)}
.card.sel{border-left-color:#60a5fa;background:rgba(96,165,250,.08)}
.card h3{font-size:.9rem;color:#f1f5f9;margin-bottom:4px;display:flex;justify-content:space-between}
.card .meta{font-size:.72rem;color:#64748b;display:flex;gap:12px;margin-bottom:6px}
.card .reason{font-size:.8rem;color:#94a3b8;line-height:1.5}
.card .tag{display:inline-block;padding:1px 7px;border-radius:8px;font-size:.68rem;margin-right:4px}
.tag-topic{background:rgba(52,211,153,.15);color:#6ee7b7}
.tag-journal{background:rgba(96,165,250,.15);color:#93c5fd}
.tag-method{background:rgba(251,146,60,.15);color:#fdba74}
.tag-theory{background:rgba(167,139,250,.15);color:#c4b5fd}
.tag-other{background:rgba(148,163,184,.15);color:#94a3b8}
.search{width:100%;padding:6px 10px;border-radius:6px;border:1px solid rgba(255,255,255,.08);background:rgba(15,23,42,.5);color:#e2e8f0;font-size:.82rem;margin-bottom:10px}
.search:focus{outline:none;border-color:#34d399}
.filters{display:flex;gap:6px;margin-bottom:10px;flex-wrap:wrap}
.fbtn{padding:3px 10px;border-radius:12px;border:1px solid rgba(255,255,255,.1);background:transparent;color:#94a3b8;cursor:pointer;font-size:.7rem}
.fbtn:hover,.fbtn.on{background:rgba(52,211,153,.15);border-color:#34d399;color:#6ee7b7}
.empty{text-align:center;padding:40px;color:#475569;font-size:.85rem}
.detail{display:none}
.detail.on{display:block}
.alternatives{margin-top:8px}
.alt-item{padding:6px 10px;margin:3px 0;background:rgba(239,68,68,.06);border-radius:6px;font-size:.78rem;border-left:2px solid #f97316}
.alt-item .label{color:#f97316;font-size:.68rem;font-weight:600}
.stats{display:flex;gap:16px;margin:10px 0}
.stat{text-align:center}
.stat .v{font-size:1.3rem;font-weight:700;color:#34d399}
.stat .l{font-size:.68rem;color:#475569}
::-webkit-scrollbar{width:5px}::-webkit-scrollbar-thumb{background:rgba(100,116,139,.3)}
@media(max-width:800px){.layout{grid-template-columns:1fr}}
</style>
</head>
<body>
<div class="hdr">
<h1>&#x1F4CB; 决策记录器</h1>
<div class="sub">记录每一个重要决定，半年后回看</div>
</div>
<div class="layout">
<div class="panel">
<h2>➕ 新增决策</h2>
<div class="f">
<label>决策标题</label>
<input id="title" placeholder="例：选择Trust作为核心变量">
<label>分类</label>
<select id="category">
<option value="topic">选题</option>
<option value="journal">投稿期刊</option>
<option value="method">研究方法</option>
<option value="theory">理论框架</option>
<option value="data">数据来源</option>
<option value="other">其他</option>
</select>
<label>决策理由</label>
<textarea id="reason" placeholder="为什么做出这个决定？当时考虑了什么？"></textarea>
<label>考虑过的其他选项（每行一个）</label>
<textarea id="alts" placeholder="例：&#10;选项A：选Satisfaction&#10;选项B：选Engagement" style="min-height:60px"></textarea>
<label>预计回顾日期</label>
<input id="reviewDate" type="date">
<label>标签（逗号分隔）</label>
<input id="tags" placeholder="例：博士论文, 核心变量, MISQ">
<div class="actions">
<button class="btn btn-p" onclick="save()">保存决策</button>
<button class="btn btn-e" onclick="exportAll()">导出全部</button>
</div>
</div>
</div>
<div class="panel">
<h2>📋 决策列表</h2>
<input class="search" id="search" placeholder="搜索决策..." oninput="render()">
<div class="filters">
<button class="fbtn on" onclick="filterCat(this,'all')">全部</button>
<button class="fbtn" onclick="filterCat(this,'topic')">选题</button>
<button class="fbtn" onclick="filterCat(this,'journal')">期刊</button>
<button class="fbtn" onclick="filterCat(this,'method')">方法</button>
<button class="fbtn" onclick="filterCat(this,'theory')">理论</button>
<button class="fbtn" onclick="filterCat(this,'data')">数据</button>
<button class="fbtn" onclick="filterCat(this,'other')">其他</button>
</div>
<div class="stats">
<div class="stat"><div class="v" id="totalCount">0</div><div class="l">决策总数</div></div>
<div class="stat"><div class="v" id="thisMonth">0</div><div class="l">本月新增</div></div>
<div class="stat"><div class="v" id="reviewSoon">0</div><div class="l">待回顾</div></div>
</div>
<div class="list" id="list"></div>
</div>
</div>
<script>
var data=JSON.parse(localStorage.getItem('decisions')||'[]');
var catFilter='all';
var catMap={topic:'选题',journal:'投稿期刊',method:'研究方法',theory:'理论框架',data:'数据来源',other:'其他'};
var tagMap={topic:'tag-topic',journal:'tag-journal',method:'tag-method',theory:'tag-theory',other:'tag-other'};
var editing=null;

function save(){
  var title=document.getElementById('title').value.trim();
  var cat=document.getElementById('category').value;
  var reason=document.getElementById('reason').value.trim();
  var alts=document.getElementById('alts').value.trim().split('\\n').filter(function(x){return x.trim();});
  var review=document.getElementById('reviewDate').value;
  var tags=document.getElementById('tags').value.trim().split(/[,，]/).filter(function(x){return x.trim();});
  if(!title){alert('请输入标题');return;}
  if(!reason){alert('请输入理由');return;}
  
  if(editing!==null){
    data[editing]={title:title,category:cat,reason:reason,alternatives:alts,reviewDate:review,tags:tags,date:data[editing].date,id:data[editing].id};
    editing=null;
  }else{
    data.unshift({id:Date.now(),title:title,category:cat,reason:reason,alternatives:alts,reviewDate:review,tags:tags,date:new Date().toISOString()});
  }
  localStorage.setItem('decisions',JSON.stringify(data));
  clearForm();render();
}

function clearForm(){
  document.getElementById('title').value='';
  document.getElementById('reason').value='';
  document.getElementById('alts').value='';
  document.getElementById('reviewDate').value='';
  document.getElementById('tags').value='';
  document.getElementById('category').value='topic';
  editing=null;
}

function render(){
  var q=document.getElementById('search').value.toLowerCase();
  var list=document.getElementById('list');
  var filtered=data.filter(function(d){
    if(catFilter!=='all'&&d.category!==catFilter)return false;
    if(q&&!((d.title+d.reason+(d.tags||[]).join(' ')).toLowerCase().includes(q)))return false;
    return true;
  });
  
  if(!filtered.length){list.innerHTML='<div class="empty">暂无决策记录<br>在左侧填写后保存</div>';updateStats();return;}
  
  list.innerHTML=filtered.map(function(d,i){
    var realIdx=data.indexOf(d);
    var dateStr=new Date(d.date).toLocaleDateString('zh-CN');
    var catLabel=catMap[d.category]||d.category;
    var tagCls=tagMap[d.category]||'tag-other';
    var tagsHtml=(d.tags||[]).map(function(t){return '<span class="tag '+tagCls+'">'+t.trim()+'</span>';}).join('');
    var reviewHtml=d.reviewDate?'<span>&#x1F4C5; '+d.reviewDate+'</span>':'';
    return '<div class="card" onclick="showDetail('+realIdx+')"><h3><span>'+d.title+'</span><span class="tag '+tagCls+'">'+catLabel+'</span></h3><div class="meta"><span>'+dateStr+'</span>'+reviewHtml+'</div><div class="reason">'+d.reason.substring(0,80)+(d.reason.length>80?'...':'')+'</div><div style="margin-top:4px">'+tagsHtml+'</div></div>';
  }).join('');
  updateStats();
}

function showDetail(idx){
  var d=data[idx];if(!d)return;
  var dateStr=new Date(d.date).toLocaleDateString('zh-CN',{year:'numeric',month:'long',day:'numeric',hour:'2-digit',minute:'2-digit'});
  var catLabel=catMap[d.category]||d.category;
  var tagCls=tagMap[d.category]||'tag-other';
  var tagsHtml=(d.tags||[]).map(function(t){return '<span class="tag '+tagCls+'">'+t.trim()+'</span>';}).join('');
  var altsHtml='';
  if(d.alternatives&&d.alternatives.length){
    altsHtml='<div class="alternatives"><label style="font-size:.72rem;color:#64748b;display:block;margin:8px 0 4px">当时考虑过的其他选项</label>';
    d.alternatives.forEach(function(a){altsHtml+='<div class="alt-item"><div class="label">备选</div>'+a.trim()+'</div>';});
    altsHtml+='</div>';
  }
  var reviewHtml=d.reviewDate?'<div style="margin-top:8px;font-size:.78rem;color:#60a5fa">&#x1F4C5; 预计回顾: '+d.reviewDate+'</div>':'';
  
  var html='<div class="card sel"><h3><span>'+d.title+'</span><span class="tag '+tagCls+'">'+catLabel+'</span></h3>';
  html+='<div class="meta"><span>记录时间: '+dateStr+'</span></div>';
  html+='<div style="margin:8px 0;font-size:.85rem;color:#e2e8f0;line-height:1.6">'+d.reason+'</div>';
  html+=altsHtml;
  html+='<div style="margin-top:6px">'+tagsHtml+'</div>';
  html+=reviewHtml;
  html+='<div class="actions" style="margin-top:12px"><button class="btn btn-e" onclick="editRec('+idx+')">编辑</button><button class="btn btn-d" onclick="delRec('+idx+')">删除</button></div>';
  html+='</div>';
  
  document.getElementById('list').innerHTML=html;
}

function editRec(idx){
  var d=data[idx];if(!d)return;
  editing=idx;
  document.getElementById('title').value=d.title;
  document.getElementById('category').value=d.category;
  document.getElementById('reason').value=d.reason;
  document.getElementById('alts').value=(d.alternatives||[]).join('\\n');
  document.getElementById('reviewDate').value=d.reviewDate||'';
  document.getElementById('tags').value=(d.tags||[]).join(', ');
  window.scrollTo({top:0,behavior:'smooth'});
}

function delRec(idx){
  if(!confirm('确认删除这条决策？'))return;
  data.splice(idx,1);
  localStorage.setItem('decisions',JSON.stringify(data));
  render();
}

function filterCat(btn,cat){
  document.querySelectorAll('.fbtn').forEach(function(b){b.classList.remove('on');});
  btn.classList.add('on');
  catFilter=cat;render();
}

function updateStats(){
  document.getElementById('totalCount').textContent=data.length;
  var now=new Date(),monthStart=new Date(now.getFullYear(),now.getMonth(),1);
  var thisM=data.filter(function(d){return new Date(d.date)>=monthStart;}).length;
  document.getElementById('thisMonth').textContent=thisM;
  var soon=data.filter(function(d){return d.reviewDate&&new Date(d.reviewDate)<=new Date(Date.now()+7*86400000);}).length;
  document.getElementById('reviewSoon').textContent=soon;
}

function exportAll(){
  var txt='决策记录导出 - '+new Date().toLocaleDateString('zh-CN')+'\\n'+'='.repeat(50)+'\\n\\n';
  data.forEach(function(d,i){
    txt+='【'+(i+1)+'】'+d.title+'\\n';
    txt+='分类: '+(catMap[d.category]||d.category)+'\\n';
    txt+='时间: '+new Date(d.date).toLocaleDateString('zh-CN')+'\\n';
    txt+='理由: '+d.reason+'\\n';
    if(d.alternatives&&d.alternatives.length)txt+='备选: '+d.alternatives.join(' | ')+'\\n';
    if(d.reviewDate)txt+='回顾日期: '+d.reviewDate+'\\n';
    if(d.tags&&d.tags.length)txt+='标签: '+d.tags.join(', ')+'\\n';
    txt+='\\n'+'-'.repeat(40)+'\\n\\n';
  });
  var blob=new Blob([txt],{type:'text/plain;charset=utf-8'});
  var a=document.createElement('a');a.download='decision_log_'+new Date().toISOString().slice(0,10)+'.txt';a.href=URL.createObjectURL(blob);a.click();
}

render();
</script>
</body>
</html>'''

with open(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\decision_recorder.html', 'w', encoding='utf-8') as f:
    f.write(html)

import shutil
shutil.copy(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\decision_recorder.html', r'C:\Users\Administrator\.openclaw\canvas\documents\theory-db\decision_recorder.html')
print(f'Done! {len(html)} bytes')
