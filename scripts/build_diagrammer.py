#!/usr/bin/env python3
"""Build Research Model Diagrammer - drag & drop SEM path generator"""
import json

# Load variable universe for the component palette
with open(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\variable_universe.json', 'r', encoding='utf-8') as f:
    vdb = json.load(f)

var_names = list(vdb['variables'].keys())
var_zh = {k: v.get('name_zh', k) for k, v in vdb['variables'].items()}

html = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>论文研究模型绘图器 - SEM Path Diagram</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Microsoft YaHei',sans-serif;background:#0f172a;color:#e2e8f0;overflow:hidden;height:100vh}
.toolbar{display:flex;align-items:center;gap:8px;padding:8px 12px;background:rgba(30,41,59,.9);border-bottom:1px solid rgba(255,255,255,.06);flex-wrap:wrap}
.toolbar h1{font-size:1rem;color:#a78bfa;margin-right:12px}
.btn{padding:5px 12px;border-radius:6px;border:1px solid rgba(255,255,255,.15);background:rgba(255,255,255,.05);color:#e2e8f0;cursor:pointer;font-size:.78rem;transition:all .12s}
.btn:hover{background:rgba(167,139,250,.2);border-color:#a78bfa}
.btn.pri{background:rgba(99,102,241,.3);border-color:#6366f1}
.btn.danger{background:rgba(239,68,68,.2);border-color:#ef4444;color:#fca5a5}
.sep{width:1px;height:24px;background:rgba(255,255,255,.1)}
.label{font-size:.72rem;color:#64748b}
select,input[type=text]{padding:4px 8px;border-radius:5px;border:1px solid rgba(255,255,255,.1);background:rgba(15,23,42,.8);color:#e2e8f0;font-size:.78rem}
.layout{display:flex;height:calc(100vh - 44px)}
.palette{width:220px;background:rgba(20,27,45,.95);border-right:1px solid rgba(255,255,255,.06);display:flex;flex-direction:column}
.palette h2{font-size:.82rem;padding:10px 12px;color:#94a3b8;border-bottom:1px solid rgba(255,255,255,.04)}
.palette .search{margin:8px}
.palette .list{flex:1;overflow-y:auto;padding:0 6px}
.palette .item{padding:6px 8px;margin:2px 0;border-radius:6px;cursor:grab;font-size:.78rem;display:flex;justify-content:space-between;transition:background .12s}
.palette .item:hover{background:rgba(99,102,241,.15)}
.palette .item .zh{color:#94a3b8;font-size:.7rem}
.palette .item:active{cursor:grabbing}
.palette .sections{padding:4px 8px}
.palette .sec-title{font-size:.7rem;color:#64748b;margin:6px 0 4px;text-transform:uppercase;letter-spacing:.5px}
.palette .sec-item{padding:5px 8px;margin:1px 0;border-radius:5px;cursor:grab;font-size:.78rem;background:rgba(99,102,241,.08);border:1px dashed rgba(99,102,241,.3);text-align:center;transition:all .12s}
.palette .sec-item:hover{background:rgba(99,102,241,.2)}
.canvas-wrap{flex:1;position:relative;overflow:hidden;background:#0f172a}
#canvas{display:block;width:100%;height:100%}
.props{width:240px;background:rgba(20,27,45,.95);border-left:1px solid rgba(255,255,255,.06);padding:12px;overflow-y:auto}
.props h2{font-size:.82rem;color:#94a3b8;margin-bottom:10px}
.prop-row{margin-bottom:8px}
.prop-row label{display:block;font-size:.72rem;color:#64748b;margin-bottom:2px}
.prop-row input,.prop-row select{width:100%}
.tip{position:fixed;background:rgba(15,23,42,.95);border:1px solid rgba(255,255,255,.15);border-radius:6px;padding:6px 10px;font-size:.75rem;pointer-events:none;z-index:999;opacity:0}
</style>
</head>
<body>
<div class="toolbar">
<h1>📐 模型绘图器</h1>
<button class="btn pri" onclick="exportPNG()">📥 导出PNG</button>
<button class="btn pri" onclick="exportSVG()">📥 导出SVG</button>
<div class="sep"></div>
<span class="label">样式:</span>
<select id="styleMode" onchange="redraw()">
<option value="academic">学术论文风格</option>
<option value="sem">SEM路径图</option>
<option value="simple">简洁风格</option>
</select>
<div class="sep"></div>
<button class="btn" onclick="addArrow()">➡️ 添加路径</button>
<button class="btn" onclick="addMediator()">🔄 添加中介</button>
<button class="btn" onclick="addModerator()">⚡ 添加调节</button>
<div class="sep"></div>
<button class="btn danger" onclick="deleteSelected()">🗑️ 删除</button>
<button class="btn danger" onclick="clearAll()">清空画布</button>
<div class="sep"></div>
<span class="label">系数:</span>
<input type="text" id="coeffInput" placeholder="β=0.xx" style="width:80px" onchange="updateCoeff()">
</div>
<div class="layout">
<div class="palette">
<h2>🧩 变量组件</h2>
<input class="search sbox" placeholder="搜索变量…" oninput="filterVars(this.value)" style="width:calc(100% - 12px);margin:8px">
<div class="sections">
<div class="sec-title">图形元素</div>
<div class="sec-item" draggable="true" ondragstart="dragNew(event,'IV')" style="border-color:#60a5fa">📤 自变量 IV</div>
<div class="sec-item" draggable="true" ondragstart="dragNew(event,'DV')" style="border-color:#34d399">📥 因变量 DV</div>
<div class="sec-item" draggable="true" ondragstart="dragNew(event,'M')" style="border-color:#f59e0b">🔄 中介 M</div>
<div class="sec-item" draggable="true" ondragstart="dragNew(event,'Mod')" style="border-color:#a78bfa">⚡ 调节 Mod</div>
<div class="sec-item" draggable="true" ondragstart="dragNew(event,'Control')" style="border-color:#64748b">📊 控制变量</div>
</div>
<div class="list" id="varList"></div>
</div>
<div class="canvas-wrap">
<canvas id="canvas"></canvas>
</div>
<div class="props">
<h2>📋 属性面板</h2>
<div id="propContent">
<p style="font-size:.78rem;color:#475569">点击画布上的节点<br>查看和编辑属性</p>
</div>
</div>
</div>
<div class="tip" id="tip"></div>
<script>
var varZh=''' + json.dumps(var_zh, ensure_ascii=False) + ''';
var varList=''' + json.dumps(var_names) + ''';

// Populate variable list
var vl=document.getElementById('varList');
varList.forEach(function(n){
  var d=document.createElement('div');d.className='item';d.draggable=true;
  d.innerHTML='<span>'+n+'</span><span class="zh">'+(varZh[n]||'')+'</span>';
  d.ondragstart=function(e){dragNew(e,'IV',n);};
  vl.appendChild(d);
});
function filterVars(f){f=f.toLowerCase();vl.querySelectorAll('.item').forEach(function(d){d.style.display=d.textContent.toLowerCase().includes(f)?'flex':'none';});}

// Canvas state
var canvas=document.getElementById('canvas');
var ctx=canvas.getContext('2d');
var nodes=[],edges=[];
var selected=null,dragging=null,connectFrom=null;
var offsetX=0,offsetY=0,mouseX=0,mouseY=0;
var W,H;

function resize(){var r=canvas.parentElement.getBoundingClientRect();W=r.width;H=r.height;canvas.width=W*2;canvas.height=H*2;canvas.style.width=W+'px';canvas.style.height=H+'px';ctx.scale(2,2);redraw();}
window.addEventListener('resize',resize);resize();

// Node types
var typeStyles={
  IV:{color:'#3b82f6',border:'#60a5fa',shape:'rect',label:'IV'},
  DV:{color:'#059669',border:'#34d399',shape:'rect',label:'DV'},
  M:{color:'#d97706',border:'#f59e0b',shape:'diamond',label:'M'},
  Mod:{color:'#7c3aed',border:'#a78bfa',shape:'diamond',label:'Mod'},
  Control:{color:'#475569',border:'#64748b',shape:'oval',label:'Ctrl'},
  Custom:{color:'#6366f1',border:'#818cf8',shape:'rect',label:''}
};

function addNode(type,name,x,y){
  var s=typeStyles[type]||typeStyles.Custom;
  nodes.push({id:Date.now()+Math.random(),type:type,name:name||s.label,zh:varZh[name]||'',x:x,y:y,w:120,h:50,color:s.color,border:s.border,shape:s.shape});
  redraw();
}

function addEdge(from,to,label){
  edges.push({id:Date.now()+Math.random(),from:from,to:to,label:label||''});
  redraw();
}

function dragNew(e,type,name){
  e.dataTransfer.setData('type',type);
  e.dataTransfer.setData('name',name||'');
}

canvas.addEventListener('dragover',function(e){e.preventDefault();});
canvas.addEventListener('drop',function(e){
  e.preventDefault();
  var r=canvas.getBoundingClientRect();
  var x=e.clientX-r.left,y=e.clientY-r.top;
  var type=e.dataTransfer.getData('type');
  var name=e.dataTransfer.getData('name');
  if(!name){name=prompt('输入变量名称:');if(!name)return;}
  addNode(type,name,x,y);
});

// Mouse interaction
canvas.addEventListener('mousedown',function(e){
  var r=canvas.getBoundingClientRect();
  var x=e.clientX-r.left,y=e.clientY-r.top;
  selected=null;
  for(var i=nodes.length-1;i>=0;i--){
    var n=nodes[i];
    if(x>=n.x-n.w/2&&x<=n.x+n.w/2&&y>=n.y-n.h/2&&y<=n.y+n.h/2){
      selected=n;dragging=n;offsetX=x-n.x;offsetY=y-n.y;
      showProps(n);redraw();return;
    }
  }
  // Check edges
  for(var i=edges.length-1;i>=0;i--){
    var e2=edges[i];
    var fn=nodes.find(function(n){return n.id===e2.from;});
    var tn=nodes.find(function(n){return n.id===e2.to;});
    if(fn&&tn){
      var mx=(fn.x+tn.x)/2,my=(fn.y+tn.y)/2;
      if(Math.abs(x-mx)<20&&Math.abs(y-my)<15){
        selected=e2;showEdgeProps(e2);redraw();return;
      }
    }
  }
  showProps(null);redraw();
});

canvas.addEventListener('mousemove',function(e){
  var r=canvas.getBoundingClientRect();
  mouseX=e.clientX-r.left;mouseY=e.clientY-r.top;
  if(dragging){
    dragging.x=mouseX-offsetX;dragging.y=mouseY-offsetY;
    redraw();
  }
});

canvas.addEventListener('mouseup',function(){dragging=null;});

canvas.addEventListener('dblclick',function(e){
  var r=canvas.getBoundingClientRect();
  var x=e.clientX-r.left,y=e.clientY-r.top;
  for(var i=nodes.length-1;i>=0;i--){
    var n=nodes[i];
    if(x>=n.x-n.w/2&&x<=n.x+n.w/2&&y>=n.y-n.h/2&&y<=n.y+n.h/2){
      var newName=prompt('修改变量名称:',n.name);
      if(newName){n.name=newName;n.zh=varZh[newName]||'';}
      redraw();return;
    }
  }
});

// Drawing
function redraw(){
  ctx.clearRect(0,0,W,H);
  
  // Grid
  ctx.strokeStyle='rgba(255,255,255,.03)';ctx.lineWidth=1;
  for(var x=0;x<W;x+=40){ctx.beginPath();ctx.moveTo(x,0);ctx.lineTo(x,H);ctx.stroke();}
  for(var y=0;y<H;y+=40){ctx.beginPath();ctx.moveTo(0,y);ctx.lineTo(W,y);ctx.stroke();}
  
  var style=document.getElementById('styleMode').value;
  
  // Draw edges
  edges.forEach(function(e){
    var fn=nodes.find(function(n){return n.id===e.from;});
    var tn=nodes.find(function(n){return n.id===e.to;});
    if(!fn||!tn)return;
    
    ctx.strokeStyle=e===selected?'#fbbf24':'rgba(148,163,184,.6)';
    ctx.lineWidth=e===selected?2.5:1.5;
    ctx.beginPath();
    ctx.moveTo(fn.x,fn.y);ctx.lineTo(tn.x,tn.y);ctx.stroke();
    
    // Arrow
    var angle=Math.atan2(tn.y-fn.y,tn.x-fn.x);
    var ax=tn.x-Math.cos(angle)*(tn.w/2+5);
    var ay=tn.y-Math.sin(angle)*(tn.h/2+5);
    ctx.fillStyle=ctx.strokeStyle;
    ctx.beginPath();
    ctx.moveTo(ax,ay);
    ctx.lineTo(ax-10*Math.cos(angle-.3),ay-10*Math.sin(angle-.3));
    ctx.lineTo(ax-10*Math.cos(angle+.3),ay-10*Math.sin(angle+.3));
    ctx.closePath();ctx.fill();
    
    // Label
    if(e.label){
      var mx=(fn.x+tn.x)/2,my=(fn.y+tn.y)/2-12;
      ctx.font='bold 11px sans-serif';ctx.textAlign='center';ctx.textBaseline='middle';
      ctx.fillStyle='rgba(15,23,42,.8)';
      var tw=ctx.measureText(e.label).width+8;
      ctx.fillRect(mx-tw/2,my-8,tw,16);
      ctx.fillStyle='#fbbf24';ctx.fillText(e.label,mx,my);
    }
  });
  
  // Draw nodes
  nodes.forEach(function(n){
    var s=typeStyles[n.type]||typeStyles.Custom;
    var sel=n===selected;
    
    ctx.save();
    
    // Shadow
    if(sel){ctx.shadowColor='rgba(167,139,250,.4)';ctx.shadowBlur=15;}
    
    if(n.shape==='diamond'){
      ctx.beginPath();
      ctx.moveTo(n.x,n.y-n.h/2);ctx.lineTo(n.x+n.w/2,n.y);
      ctx.lineTo(n.x,n.y+n.h/2);ctx.lineTo(n.x-n.w/2,n.y);
      ctx.closePath();
      ctx.fillStyle=n.color+'33';ctx.fill();
      ctx.strokeStyle=sel?'#fbbf24':n.border;ctx.lineWidth=sel?2.5:1.5;ctx.stroke();
    } else if(n.shape==='oval'){
      ctx.beginPath();ctx.ellipse(n.x,n.y,n.w/2,n.h/2,0,0,Math.PI*2);
      ctx.fillStyle=n.color+'33';ctx.fill();
      ctx.strokeStyle=sel?'#fbbf24':n.border;ctx.lineWidth=sel?2.5:1.5;ctx.stroke();
    } else {
      var r=8;
      ctx.beginPath();
      ctx.moveTo(n.x-n.w/2+r,n.y-n.h/2);ctx.lineTo(n.x+n.w/2-r,n.y-n.h/2);
      ctx.quadraticCurveTo(n.x+n.w/2,n.y-n.h/2,n.x+n.w/2,n.y-n.h/2+r);
      ctx.lineTo(n.x+n.w/2,n.y+n.h/2-r);ctx.quadraticCurveTo(n.x+n.w/2,n.y+n.h/2,n.x+n.w/2-r,n.y+n.h/2);
      ctx.lineTo(n.x-n.w/2+r,n.y+n.h/2);ctx.quadraticCurveTo(n.x-n.w/2,n.y+n.h/2,n.x-n.w/2,n.y+n.h/2-r);
      ctx.lineTo(n.x-n.w/2,n.y-n.h/2+r);ctx.quadraticCurveTo(n.x-n.w/2,n.y-n.h/2,n.x-n.w/2+r,n.y-n.h/2);
      ctx.closePath();
      ctx.fillStyle=n.color+'33';ctx.fill();
      ctx.strokeStyle=sel?'#fbbf24':n.border;ctx.lineWidth=sel?2.5:1.5;ctx.stroke();
    }
    
    ctx.restore();
    
    // Text
    ctx.font='bold 11px sans-serif';ctx.textAlign='center';ctx.textBaseline='middle';
    ctx.fillStyle='#f1f5f9';
    ctx.fillText(n.name,n.x,n.y-6);
    if(n.zh){
      ctx.font='9px sans-serif';ctx.fillStyle='#94a3b8';
      ctx.fillText(n.zh,n.x,n.y+8);
    }
    
    // Type badge
    ctx.font='bold 8px sans-serif';ctx.fillStyle=n.border;
    ctx.fillText(s.label,n.x,n.y-n.h/2-8);
  });
}

// Properties panel
function showProps(n){
  if(!n){document.getElementById('propContent').innerHTML='<p style="font-size:.78rem;color:#475569">点击画布上的节点<br>查看和编辑属性</p>';return;}
  var html='<div class="prop-row"><label>变量名</label><input value="'+n.name+'" onchange="selected.name=this.value;redraw()"></div>';
  html+='<div class="prop-row"><label>中文名</label><input value="'+n.zh+'" onchange="selected.zh=this.value;redraw()"></div>';
  html+='<div class="prop-row"><label>类型</label><select onchange="changeType(this.value)">';
  ['IV','DV','M','Mod','Control'].forEach(function(t){html+='<option value="'+t+'"'+(n.type===t?' selected':'')+'>'+t+'</option>';});
  html+='</select></div>';
  html+='<div class="prop-row"><label>宽度</label><input type="range" min="80" max="200" value="'+n.w+'" oninput="selected.w=+this.value;redraw()"></div>';
  document.getElementById('propContent').innerHTML=html;
}
function showEdgeProps(e){
  var html='<div class="prop-row"><label>路径系数</label><input value="'+(e.label||'')+'" onchange="selected.label=this.value;redraw()" placeholder="β=0.xx"></div>';
  html+='<div class="prop-row"><button class="btn danger" onclick="deleteSelected()">删除路径</button></div>';
  document.getElementById('propContent').innerHTML=html;
}
function changeType(t){
  var s=typeStyles[t];selected.type=t;selected.color=s.color;selected.border=s.border;selected.shape=s.shape;redraw();
}

function addArrow(){
  if(nodes.length<2){alert('请先添加至少2个变量');return;}
  var from=prompt('输入起点变量名:');if(!from)return;
  var to=prompt('输入终点变量名:');if(!to)return;
  var fn=nodes.find(function(n){return n.name===from;});
  var tn=nodes.find(function(n){return n.name===to;});
  if(!fn||!tn){alert('找不到变量');return;}
  var label=prompt('路径系数 (可选):')||'';
  addEdge(fn.id,tn.id,label);
}
function addMediator(){
  var name=prompt('输入中介变量名称:');if(!name)return;
  addNode('M',name,W/2,H/2);
}
function addModerator(){
  var name=prompt('输入调节变量名称:');if(!name)return;
  addNode('Mod',name,W/2,H/2);
}
function deleteSelected(){
  if(!selected)return;
  var idx=nodes.indexOf(selected);
  if(idx>=0){nodes.splice(idx,1);edges=edges.filter(function(e){return e.from!==selected.id&&e.to!==selected.id;});}
  else{idx=edges.indexOf(selected);if(idx>=0)edges.splice(idx,1);}
  selected=null;showProps(null);redraw();
}
function clearAll(){if(confirm('确定清空画布？')){nodes=[];edges=[];selected=null;showProps(null);redraw();}}
function updateCoeff(){if(selected&&edges.indexOf(selected)>=0){selected.label=document.getElementById('coeffInput').value;redraw();}}

// Export PNG
function exportPNG(){
  var tmpCanvas=document.createElement('canvas');tmpCanvas.width=W*3;tmpCanvas.height=H*3;
  var tc=tmpCanvas.getContext('2d');tc.scale(3,3);
  tc.fillStyle='#ffffff';tc.fillRect(0,0,W,H);
  // Redraw on white background
  edges.forEach(function(e){
    var fn=nodes.find(function(n){return n.id===e.from;});var tn=nodes.find(function(n){return n.id===e.to;});
    if(!fn||!tn)return;
    tc.strokeStyle='#334155';tc.lineWidth=1.5;tc.beginPath();tc.moveTo(fn.x,fn.y);tc.lineTo(tn.x,tn.y);tc.stroke();
    var angle=Math.atan2(tn.y-fn.y,tn.x-fn.x);var ax=tn.x-Math.cos(angle)*(tn.w/2+5);var ay=tn.y-Math.sin(angle)*(tn.h/2+5);
    tc.fillStyle='#334155';tc.beginPath();tc.moveTo(ax,ay);tc.lineTo(ax-10*Math.cos(angle-.3),ay-10*Math.sin(angle-.3));tc.lineTo(ax-10*Math.cos(angle+.3),ay-10*Math.sin(angle+.3));tc.closePath();tc.fill();
    if(e.label){var mx=(fn.x+tn.x)/2,my=(fn.y+tn.y)/2-12;tc.font='bold 11px sans-serif';tc.textAlign='center';tc.fillStyle='#1e293b';tc.fillText(e.label,mx,my);}
  });
  nodes.forEach(function(n){
    tc.save();
    if(n.shape==='diamond'){tc.beginPath();tc.moveTo(n.x,n.y-n.h/2);tc.lineTo(n.x+n.w/2,n.y);tc.lineTo(n.x,n.y+n.h/2);tc.lineTo(n.x-n.w/2,n.y);tc.closePath();tc.fillStyle='#fff';tc.fill();tc.strokeStyle=n.border;tc.lineWidth=2;tc.stroke();}
    else if(n.shape==='oval'){tc.beginPath();tc.ellipse(n.x,n.y,n.w/2,n.h/2,0,0,Math.PI*2);tc.fillStyle='#fff';tc.fill();tc.strokeStyle=n.border;tc.lineWidth=2;tc.stroke();}
    else{var r=8;tc.beginPath();tc.moveTo(n.x-n.w/2+r,n.y-n.h/2);tc.lineTo(n.x+n.w/2-r,n.y-n.h/2);tc.quadraticCurveTo(n.x+n.w/2,n.y-n.h/2,n.x+n.w/2,n.y-n.h/2+r);tc.lineTo(n.x+n.w/2,n.y+n.h/2-r);tc.quadraticCurveTo(n.x+n.w/2,n.y+n.h/2,n.x+n.w/2-r,n.y+n.h/2);tc.lineTo(n.x-n.w/2+r,n.y+n.h/2);tc.quadraticCurveTo(n.x-n.w/2,n.y+n.h/2,n.x-n.w/2,n.y+n.h/2-r);tc.lineTo(n.x-n.w/2,n.y-n.h/2+r);tc.quadraticCurveTo(n.x-n.w/2,n.y-n.h/2,n.x-n.w/2+r,n.y-n.h/2);tc.closePath();tc.fillStyle='#fff';tc.fill();tc.strokeStyle=n.border;tc.lineWidth=2;tc.stroke();}
    tc.restore();
    tc.font='bold 11px sans-serif';tc.textAlign='center';tc.textBaseline='middle';tc.fillStyle='#1e293b';tc.fillText(n.name,n.x,n.y-6);
    if(n.zh){tc.font='9px sans-serif';tc.fillStyle='#64748b';tc.fillText(n.zh,n.x,n.y+8);}
    tc.font='bold 8px sans-serif';tc.fillStyle=n.border;tc.fillText(typeStyles[n.type].label,n.x,n.y-n.h/2-8);
  });
  var link=document.createElement('a');link.download='research_model.png';link.href=tmpCanvas.toDataURL('image/png');link.click();
}

// Export SVG
function exportSVG(){
  var svg='<?xml version="1.0" encoding="UTF-8"?>\\n<svg xmlns="http://www.w3.org/2000/svg" width="'+W+'" height="'+H+'" viewBox="0 0 '+W+' '+H+'">\\n';
  svg+='<rect width="100%" height="100%" fill="#ffffff"/>\\n';
  edges.forEach(function(e){
    var fn=nodes.find(function(n){return n.id===e.from;});var tn=nodes.find(function(n){return n.id===e.to;});
    if(!fn||!tn)return;
    svg+='<line x1="'+fn.x+'" y1="'+fn.y+'" x2="'+tn.x+'" y2="'+tn.y+'" stroke="#334155" stroke-width="1.5"/>\\n';
    var angle=Math.atan2(tn.y-fn.y,tn.x-fn.x);var ax=tn.x-Math.cos(angle)*(tn.w/2+5);var ay=tn.y-Math.sin(angle)*(tn.h/2+5);
    var p1x=ax-10*Math.cos(angle-.3),p1y=ay-10*Math.sin(angle-.3),p2x=ax-10*Math.cos(angle+.3),p2y=ay-10*Math.sin(angle+.3);
    svg+='<polygon points="'+ax+','+ay+' '+p1x+','+p1y+' '+p2x+','+p2y+'" fill="#334155"/>\\n';
    if(e.label){svg+='<text x="'+((fn.x+tn.x)/2)+'" y="'+((fn.y+tn.y)/2-12)+'" text-anchor="middle" font-size="11" font-weight="bold" fill="#1e293b">'+e.label+'</text>\\n';}
  });
  nodes.forEach(function(n){
    if(n.shape==='diamond'){svg+='<polygon points="'+n.x+','+(n.y-n.h/2)+' '+(n.x+n.w/2)+','+n.y+' '+n.x+','+(n.y+n.h/2)+' '+(n.x-n.w/2)+','+n.y+'" fill="#fff" stroke="'+n.border+'" stroke-width="2"/>\\n';}
    else if(n.shape==='oval'){svg+='<ellipse cx="'+n.x+'" cy="'+n.y+'" rx="'+(n.w/2)+'" ry="'+(n.h/2)+'" fill="#fff" stroke="'+n.border+'" stroke-width="2"/>\\n';}
    else{svg+='<rect x="'+(n.x-n.w/2)+'" y="'+(n.y-n.h/2)+'" width="'+n.w+'" height="'+n.h+'" rx="8" fill="#fff" stroke="'+n.border+'" stroke-width="2"/>\\n';}
    svg+='<text x="'+n.x+'" y="'+(n.y-6)+'" text-anchor="middle" font-size="11" font-weight="bold" fill="#1e293b">'+n.name+'</text>\\n';
    if(n.zh){svg+='<text x="'+n.x+'" y="'+(n.y+8)+'" text-anchor="middle" font-size="9" fill="#64748b">'+n.zh+'</text>\\n';}
    svg+='<text x="'+n.x+'" y="'+(n.y-n.h/2-8)+'" text-anchor="middle" font-size="8" font-weight="bold" fill="'+n.border+'">'+typeStyles[n.type].label+'</text>\\n';
  });
  svg+='</svg>';
  var blob=new Blob([svg],{type:'image/svg+xml'});var link=document.createElement('a');link.download='research_model.svg';link.href=URL.createObjectURL(blob);link.click();
}
</script>
</body>
</html>'''

with open(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\model_diagrammer.html', 'w', encoding='utf-8') as f:
    f.write(html)

import shutil
shutil.copy(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\model_diagrammer.html', r'C:\Users\Administrator\.openclaw\canvas\documents\theory-db\model_diagrammer.html')
print(f'Done! {len(html)} bytes')
