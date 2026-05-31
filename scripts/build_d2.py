#!/usr/bin/env python3
"""Build Model Diagrammer v2 - clean rectangles, edge connections, solid export"""
import json

with open(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\variable_universe.json','r',encoding='utf-8') as f:
    vdb=json.load(f)

var_names=list(vdb['variables'].keys())
var_zh={k:v.get('name_zh',k) for k,v in vdb['variables'].items()}

html='''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>研究模型绘图器</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Microsoft YaHei',sans-serif;background:#0f172a;color:#e2e8f0;height:100vh;overflow:hidden;user-select:none}
.bar{display:flex;align-items:center;gap:6px;padding:6px 12px;background:rgba(30,41,59,.95);border-bottom:1px solid rgba(255,255,255,.06)}
.bar h1{font-size:.92rem;color:#a78bfa;margin-right:10px}
.btn{padding:4px 10px;border-radius:5px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.04);color:#e2e8f0;cursor:pointer;font-size:.75rem}
.btn:hover{background:rgba(167,139,250,.15);border-color:#a78bfa}
.btn.p{background:rgba(99,102,241,.2);border-color:#6366f1}
.sep{width:1px;height:20px;background:rgba(255,255,255,.08)}
.lab{font-size:.7rem;color:#64748b}
input,select{padding:3px 7px;border-radius:4px;border:1px solid rgba(255,255,255,.1);background:rgba(15,23,42,.8);color:#e2e8f0;font-size:.75rem}
.wrap{display:flex;height:calc(100vh - 38px)}
.side{width:200px;background:rgba(20,27,45,.95);border-right:1px solid rgba(255,255,255,.05);display:flex;flex-direction:column}
.side h2{font-size:.78rem;padding:8px 10px;color:#94a3b8;border-bottom:1px solid rgba(255,255,255,.04)}
.side input{margin:6px;width:calc(100% - 12px)}
.list{flex:1;overflow-y:auto;padding:4px}
.it{padding:5px 7px;margin:1px 0;border-radius:5px;cursor:grab;font-size:.75rem;display:flex;justify-content:space-between}
.it:hover{background:rgba(99,102,241,.12)}
.it:active{cursor:grabbing}
.it .z{color:#64748b;font-size:.65rem}
.cvs{flex:1;position:relative;overflow:hidden}
canvas{display:block}
.rp{width:200px;background:rgba(20,27,45,.95);border-left:1px solid rgba(255,255,255,.05);padding:10px;overflow-y:auto}
.rp h2{font-size:.78rem;color:#94a3b8;margin-bottom:8px}
.pr{margin-bottom:7px}
.pr label{display:block;font-size:.68rem;color:#64748b;margin-bottom:2px}
.pr input,.pr select{width:100%}
</style>
</head>
<body>
<div class="bar">
<h1>📐 模型绘图器</h1>
<button class="btn p" id="btnRect" onclick="setTool('rect')">▭ 矩形</button>
<button class="btn p" id="btnDiamond" onclick="setTool('diamond')">◇ 菱形</button>
<button class="btn p" id="btnOval" onclick="setTool('oval')">⬭ 椭圆</button>
<div class="sep"></div>
<button class="btn" id="btnLine" onclick="setTool('line')">↗ 连线</button>
<button class="btn" id="btnSelect" onclick="setTool('select')">↖ 选择</button>
<div class="sep"></div>
<span class="lab">线条:</span>
<select id="lineStyle" onchange="redraw()"><option value="solid">实线</option><option value="dashed">虚线</option></select>
<span class="lab">箭头:</span>
<select id="arrowStyle" onchange="redraw()"><option value="end">→ 尾部</option><option value="both">↔ 双向</option><option value="none">— 无</option></select>
<div class="sep"></div>
<button class="btn" onclick="deleteSelected()">🗑️ 删除</button>
<button class="btn" onclick="clearAll()">清空</button>
<div class="sep"></div>
<button class="btn p" onclick="exportPNG('white')">PNG白底</button>
<button class="btn p" onclick="exportPNG('transparent')">PNG透明</button>
<button class="btn p" onclick="exportSVG()">SVG</button>
</div>
<div class="wrap">
<div class="side">
<h2>变量库</h2>
<input placeholder="搜索…" oninput="filterV(this.value)">
<div class="list" id="vl"></div>
</div>
<div class="cvs" id="cvsWrap"><canvas id="c"></canvas></div>
<div class="rp">
<h2>属性</h2>
<div id="props"><p style="font-size:.72rem;color:#475569">双击画布添加矩形<br>从矩形边缘拖出连线</p></div>
</div>
</div>
<script>
var varZh='''+json.dumps(var_zh,ensure_ascii=False)+''';
var varList='''+json.dumps(var_names)+''';
var el=document.getElementById('vl');
varList.forEach(function(n){var d=document.createElement('div');d.className='it';d.innerHTML='<span>'+n+'</span><span class="z">'+(varZh[n]||'')+'</span>';d.onmousedown=function(ev){startDragFromPalette(ev,n);};el.appendChild(d);});
function filterV(f){f=f.toLowerCase();el.querySelectorAll('.it').forEach(function(d){d.style.display=d.textContent.toLowerCase().includes(f)?'flex':'none';});}

var cv=document.getElementById('c'),cx=cv.getContext('2d'),wrap=document.getElementById('cvsWrap');
var W,H,nodes=[],edges=[],nid=0;
var tool='rect',sel=null,drag=null,dragOff={x:0,y:0};
var lineStart=null,lineEnd=null,isLining=false;
var EP=6;// edge probe radius

function resize(){var r=wrap.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*2;cv.height=H*2;cv.style.width=W+'px';cv.style.height=H+'px';cx.setTransform(2,0,0,2,0,0);redraw();}
window.onresize=resize;resize();

function setTool(t){tool=t;document.querySelectorAll('.bar .btn').forEach(function(b){b.style.borderColor='';});var m={rect:'btnRect',diamond:'btnDiamond',oval:'btnOval',line:'btnLine',select:'btnSelect'};if(m[t])document.getElementById(m[t]).style.borderColor='#a78bfa';}

function mkNode(shape,name,x,y){
  return{id:++nid,shape:shape,name:name||'',zh:varZh[name]||'',x:x,y:y,w:140,h:52,
    fill:'#ffffff',stroke:'#1e293b',sw:2,font:'#1e293b',fontEn:'#1e293b',fontZh:'#64748b',fs:13,r:6};
}

function mkEdge(fromNode,toNode,fromSide,toSide){
  return{id:++nid,from:fromNode.id,to:toNode.id,fs:fromSide,ts:toSide,label:''};
}

// Get edge connection point
function ep(node,side){
  if(side==='top')return{x:node.x,y:node.y-node.h/2};
  if(side==='bottom')return{x:node.x,y:node.y+node.h/2};
  if(side==='left')return{x:node.x-node.w/2,y:node.y};
  if(side==='right')return{x:node.x+node.w/2,y:node.y};
  return{x:node.x,y:node.y};
}

// Detect which side of node a point is closest to
function closestSide(node,mx,my){
  var pts={top:{x:node.x,y:node.y-node.h/2},bottom:{x:node.x,y:node.y+node.h/2},left:{x:node.x-node.w/2,y:node.y},right:{x:node.x+node.w/2,y:node.y}};
  var best='top',bd=1e9;
  for(var s in pts){var d=Math.hypot(mx-pts[s].x,my-pts[s].y);if(d<bd){bd=d;best=s;}}
  return best;
}

function hitTest(mx,my){
  for(var i=nodes.length-1;i>=0;i--){
    var n=nodes[i];
    if(mx>=n.x-n.w/2&&mx<=n.x+n.w/2&&my>=n.y-n.h/2&&my<=n.y+n.h/2)return n;
  }
  return null;
}

function edgeHitTest(mx,my){
  for(var i=edges.length-1;i>=0;i--){
    var e=edges[i];
    var fn=nodes.find(function(n){return n.id===e.from;});
    var tn=nodes.find(function(n){return n.id===e.to;});
    if(!fn||!tn)continue;
    var p1=ep(fn,e.fs),p2=ep(tn,e.ts);
    var dx=p2.x-p1.x,dy=p2.y-p1.y,len=Math.hypot(dx,dy);
    if(len<1)continue;
    var t=Math.max(0,Math.min(1,((mx-p1.x)*dx+(my-p1.y)*dy)/(len*len)));
    var px=p1.x+t*dx,py=p1.y+t*dy;
    if(Math.hypot(mx-px,my-py)<10)return e;
  }
  return null;
}

// Check if near an edge probe
function nearProbe(mx,my){
  for(var i=nodes.length-1;i>=0;i--){
    var n=nodes[i];
    var sides=['top','bottom','left','right'];
    for(var s of sides){
      var p=ep(n,s);
      if(Math.hypot(mx-p.x,my-p.y)<EP+4)return{node:n,side:s,point:p};
    }
  }
  return null;
}

// Palette drag
function startDragFromPalette(ev,name){
  ev.preventDefault();
  var r=wrap.getBoundingClientRect();
  var node=mkNode('rect',name,0,0);
  nodes.push(node);
  drag=node;dragOff={x:70,y:26};sel=node;tool='rect';
  var mv=function(e){var x=e.clientX-r.left,y=e.clientY-r.top;node.x=x;node.y=y;redraw();};
  var up=function(e){document.removeEventListener('mousemove',mv);document.removeEventListener('mouseup',up);showProps(node);redraw();};
  document.addEventListener('mousemove',mv);document.addEventListener('mouseup',up);
}

// Canvas events
cv.addEventListener('mousedown',function(e){
  var r=cv.getBoundingClientRect();
  var mx=e.clientX-r.left,my=e.clientY-r.top;
  
  if(tool==='line'){
    var probe=nearProbe(mx,my);
    if(probe){
      isLining=true;lineStart=probe;lineEnd={x:mx,y:my};
    }
    return;
  }
  
  // Check edge probes for select mode too
  if(tool==='select'){
    var probe=nearProbe(mx,my);
    if(probe){
      isLining=true;lineStart=probe;lineEnd={x:mx,y:my};
      return;
    }
  }
  
  var hit=edgeHitTest(mx,my);
  if(hit){sel=hit;showEdgeProps(hit);redraw();return;}
  
  var node=hitTest(mx,my);
  if(node){
    sel=node;drag=node;dragOff={x:mx-node.x,y:my-node.y};showProps(node);redraw();return;
  }
  sel=null;showProps(null);redraw();
});

cv.addEventListener('mousemove',function(e){
  var r=cv.getBoundingClientRect();
  var mx=e.clientX-r.left,my=e.clientY-r.top;
  
  if(isLining){
    lineEnd={x:mx,y:my};
    redraw();
    // Draw temp line
    var p=ep(lineStart.node,lineStart.side);
    cx.strokeStyle='#a78bfa';cx.lineWidth=2;cx.setLineDash([6,4]);
    cx.beginPath();cx.moveTo(p.x,p.y);cx.lineTo(mx,my);cx.stroke();cx.setLineDash([]);
    return;
  }
  
  if(drag){
    drag.x=mx-dragOff.x;drag.y=my-dragOff.y;redraw();
  }
  
  // Hover cursor on probes
  var probe=nearProbe(mx,my);
  cv.style.cursor=probe?'crosshair':(hitTest(mx,my)?'move':'default');
});

cv.addEventListener('mouseup',function(e){
  if(isLining){
    var r=cv.getBoundingClientRect();
    var mx=e.clientX-r.left,my=e.clientY-r.top;
    var endProbe=nearProbe(mx,my);
    if(endProbe&&endProbe.node.id!==lineStart.node.id){
      var edge=mkEdge(lineStart.node,endProbe.node,lineStart.side,endProbe.side);
      var label=prompt('路径系数 (可跳过):')||'';
      edge.label=label;edges.push(edge);sel=edge;showEdgeProps(edge);
    }
    isLining=false;lineStart=null;lineEnd=null;redraw();return;
  }
  drag=null;
});

cv.addEventListener('dblclick',function(e){
  var r=cv.getBoundingClientRect();
  var mx=e.clientX-r.left,my=e.clientY-r.top;
  var node=hitTest(mx,my);
  if(node){
    var n=prompt('变量名:',node.name);
    if(n){node.name=n;node.zh=varZh[n]||'';}
    showProps(node);redraw();return;
  }
  // Double click empty = add rect
  var name=prompt('输入变量名:');
  if(name){var nd=mkNode(tool==='diamond'?'diamond':tool==='oval'?'oval':'rect',name,mx,my);nodes.push(nd);sel=nd;showProps(nd);redraw();}
});

// Drawing
function redraw(){
  cx.clearRect(0,0,W,H);
  
  // Grid
  cx.strokeStyle='rgba(255,255,255,.025)';cx.lineWidth=1;
  for(var x=0;x<W;x+=30){cx.beginPath();cx.moveTo(x,0);cx.lineTo(x,H);cx.stroke();}
  for(var y=0;y<H;y+=30){cx.beginPath();cx.moveTo(0,y);cx.lineTo(W,y);cx.stroke();}
  
  // Edges
  var aStyle=document.getElementById('arrowStyle').value;
  var lStyle=document.getElementById('lineStyle').value;
  edges.forEach(function(e){
    var fn=nodes.find(function(n){return n.id===e.from;});
    var tn=nodes.find(function(n){return n.id===e.to;});
    if(!fn||!tn)return;
    var p1=ep(fn,e.fs),p2=ep(tn,e.ts);
    var isSel=e===sel;
    
    cx.strokeStyle=isSel?'#a78bfa':'#1e293b';
    cx.lineWidth=isSel?2.5:2;
    cx.setLineDash(lStyle==='dashed'?[8,4]:[]);
    cx.beginPath();cx.moveTo(p1.x,p1.y);cx.lineTo(p2.x,p2.y);cx.stroke();
    cx.setLineDash([]);
    
    // Arrows
    var angle=Math.atan2(p2.y-p1.y,p2.x-p1.x);
    function drawArrow(px,py,a){
      cx.fillStyle=cx.strokeStyle;
      cx.beginPath();cx.moveTo(px,py);cx.lineTo(px-12*Math.cos(a-.35),py-12*Math.sin(a-.35));cx.lineTo(px-12*Math.cos(a+.35),py-12*Math.sin(a+.35));cx.closePath();cx.fill();
    }
    if(aStyle==='end'||aStyle==='both')drawArrow(p2.x,p2.y,angle);
    if(aStyle==='both')drawArrow(p1.x,p1.y,angle+Math.PI);
    
    // Label
    if(e.label){
      var mx2=(p1.x+p2.x)/2,my2=(p1.y+p2.y)/2-14;
      cx.font='bold 12px sans-serif';cx.textAlign='center';cx.textBaseline='middle';
      var tw=cx.measureText(e.label).width+10;
      cx.fillStyle='#ffffff';cx.fillRect(mx2-tw/2,my2-9,tw,18);
      cx.strokeStyle='#e2e8f0';cx.lineWidth=1;cx.strokeRect(mx2-tw/2,my2-9,tw,18);
      cx.fillStyle='#1e293b';cx.fillText(e.label,mx2,my2);
    }
  });
  
  // Nodes
  nodes.forEach(function(n){
    var isSel=n===sel;
    cx.save();
    
    // Shadow
    if(isSel){cx.shadowColor='rgba(167,139,250,.3)';cx.shadowBlur=12;}
    
    cx.fillStyle=n.fill;cx.strokeStyle=isSel?'#a78bfa':n.stroke;cx.lineWidth=isSel?3:n.sw;
    
    if(n.shape==='diamond'){
      cx.beginPath();cx.moveTo(n.x,n.y-n.h/2);cx.lineTo(n.x+n.w/2,n.y);cx.lineTo(n.x,n.y+n.h/2);cx.lineTo(n.x-n.w/2,n.y);cx.closePath();cx.fill();cx.stroke();
    }else if(n.shape==='oval'){
      cx.beginPath();cx.ellipse(n.x,n.y,n.w/2,n.h/2,0,0,Math.PI*2);cx.fill();cx.stroke();
    }else{
      cx.beginPath();
      var r=n.r,x1=n.x-n.w/2,y1=n.y-n.h/2,w2=n.w,h2=n.h;
      cx.moveTo(x1+r,y1);cx.lineTo(x1+w2-r,y1);cx.quadraticCurveTo(x1+w2,y1,x1+w2,y1+r);
      cx.lineTo(x1+w2,y1+h2-r);cx.quadraticCurveTo(x1+w2,y1+h2,x1+w2-r,y1+h2);
      cx.lineTo(x1+r,y1+h2);cx.quadraticCurveTo(x1,y1+h2,x1,y1+h2-r);
      cx.lineTo(x1,y1+r);cx.quadraticCurveTo(x1,y1,x1+r,y1);cx.closePath();cx.fill();cx.stroke();
    }
    cx.restore();
    
    // Text
    cx.textAlign='center';cx.textBaseline='middle';
    cx.font='bold '+n.fs+'px sans-serif';cx.fillStyle=n.fontEn;
    cx.fillText(n.name,n.x,n.zh?n.y-8:n.y);
    if(n.zh){cx.font=(n.fs-2)+'px sans-serif';cx.fillStyle=n.fontZh;cx.fillText(n.zh,n.x,n.y+10);}
    
    // Edge probes (when selected or in line mode)
    if(isSel||tool==='line'||tool==='select'){
      var sides=['top','bottom','left','right'];
      sides.forEach(function(s){
        var p=ep(n,s);
        cx.beginPath();cx.arc(p.x,p.y,EP,0,Math.PI*2);cx.fillStyle=isSel?'#a78bfa':'rgba(99,102,241,.5)';cx.fill();
        cx.strokeStyle='#fff';cx.lineWidth=1.5;cx.stroke();
      });
    }
  });
}

// Properties
function showProps(n){
  if(!n){document.getElementById('props').innerHTML='<p style="font-size:.72rem;color:#475569">双击画布添加矩形<br>从边缘拖出连线<br>点击选中编辑</p>';return;}
  var h='<div class="pr"><label>变量名</label><input value="'+esc(n.name)+'" onchange="sel.name=this.value;redraw()"></div>';
  h+='<div class="pr"><label>中文名</label><input value="'+esc(n.zh)+'" onchange="sel.zh=this.value;redraw()"></div>';
  h+='<div class="pr"><label>形状</label><select onchange="sel.shape=this.value;redraw()">';
  ['rect','diamond','oval'].forEach(function(s){h+='<option value="'+s+'"'+(n.shape===s?' selected':'')+'>{rect:矩形,diamond:菱形,oval:椭圆}[s]+'</option>';});
  h+='</select></div>';
  h+='<div class="pr"><label>宽度 <span id="ww">'+n.w+'</span></label><input type="range" min="80" max="250" value="'+n.w+'" oninput="sel.w=+this.value;document.getElementById(ww).textContent=this.value;redraw()"></div>';
  h+='<div class="pr"><label>高度 <span id="hh">'+n.h+'</span></label><input type="range" min="30" max="120" value="'+n.h+'" oninput="sel.h=+this.value;document.getElementById(hh).textContent=this.value;redraw()"></div>';
  h+='<div class="pr"><label>边框色</label><input type="color" value="'+n.stroke+'" onchange="sel.stroke=this.value;redraw()"></div>';
  h+='<div class="pr"><label>填充色</label><input type="color" value="'+n.fill+'" onchange="sel.fill=this.value;redraw()"></div>';
  h+='<div class="pr"><label>字色</label><input type="color" value="'+n.fontEn+'" onchange="sel.fontEn=this.value;sel.font=this.value;redraw()"></div>';
  h+='<div class="pr"><label>字号</label><input type="range" min="10" max="20" value="'+n.fs+'" oninput="sel.fs=+this.value;redraw()"></div>';
  h+='<div class="pr"><label>圆角</label><input type="range" min="0" max="20" value="'+n.r+'" oninput="sel.r=+this.value;redraw()"></div>';
  h+='<br><button class="btn" onclick="deleteSelected()" style="width:100%">删除此元素</button>';
  document.getElementById('props').innerHTML=h;
}
function showEdgeProps(e){
  var h='<div class="pr"><label>路径系数</label><input value="'+esc(e.label||'')+'" onchange="sel.label=this.value;redraw()" placeholder="β=0.xx"></div>';
  h+='<div class="pr"><label>起点侧</label><select onchange="sel.fs=this.value;redraw()">';['top','bottom','left','right'].forEach(function(s){h+='<option value="'+s+'"'+(e.fs===s?' selected':'')+'>'+s+'</option>';});h+='</select></div>';
  h+='<div class="pr"><label>终点侧</label><select onchange="sel.ts=this.value;redraw()">';['top','bottom','left','right'].forEach(function(s){h+='<option value="'+s+'"'+(e.ts===s?' selected':'')+'>'+s+'</option>';});h+='</select></div>';
  h+='<br><button class="btn" onclick="deleteSelected()" style="width:100%">删除路径</button>';
  document.getElementById('props').innerHTML=h;
}
function esc(s){return(s||'').replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;');}

function deleteSelected(){
  if(!sel)return;
  var i=nodes.indexOf(sel);
  if(i>=0){nodes.splice(i,1);edges=edges.filter(function(e){return e.from!==sel.id&&e.to!==sel.id;});}
  else{i=edges.indexOf(sel);if(i>=0)edges.splice(i,1);}
  sel=null;showProps(null);redraw();
}
function clearAll(){if(confirm('清空画布？')){nodes=[];edges=[];sel=null;showProps(null);redraw();}}

// Export PNG
function exportPNG(bg){
  var tc=document.createElement('canvas');tc.width=W*3;tc.height=H*3;
  var t=tc.getContext('2d');t.scale(3,3);
  if(bg==='white'){t.fillStyle='#ffffff';t.fillRect(0,0,W,H);}
  
  edges.forEach(function(e){
    var fn=nodes.find(function(n){return n.id===e.from;});var tn=nodes.find(function(n){return n.id===e.to;});
    if(!fn||!tn)return;
    var p1=ep(fn,e.fs),p2=ep(tn,e.ts);
    var ls=document.getElementById('lineStyle').value;
    t.strokeStyle='#000000';t.lineWidth=2;t.setLineDash(ls==='dashed'?[8,4]:[]);
    t.beginPath();t.moveTo(p1.x,p1.y);t.lineTo(p2.x,p2.y);t.stroke();t.setLineDash([]);
    var as=document.getElementById('arrowStyle').value;
    var angle=Math.atan2(p2.y-p1.y,p2.x-p1.x);
    function drawA(px,py,a){t.fillStyle='#000000';t.beginPath();t.moveTo(px,py);t.lineTo(px-12*Math.cos(a-.35),py-12*Math.sin(a-.35));t.lineTo(px-12*Math.cos(a+.35),py-12*Math.sin(a+.35));t.closePath();t.fill();}
    if(as==='end'||as==='both')drawA(p2.x,p2.y,angle);
    if(as==='both')drawA(p1.x,p1.y,angle+Math.PI);
    if(e.label){var mx2=(p1.x+p2.x)/2,my2=(p1.y+p2.y)/2-14;t.font='bold 12px sans-serif';t.textAlign='center';t.textBaseline='middle';t.fillStyle='#000000';t.fillText(e.label,mx2,my2);}
  });
  
  nodes.forEach(function(n){
    t.save();t.fillStyle=n.fill;t.strokeStyle='#000000';t.lineWidth=2;
    if(n.shape==='diamond'){t.beginPath();t.moveTo(n.x,n.y-n.h/2);t.lineTo(n.x+n.w/2,n.y);t.lineTo(n.x,n.y+n.h/2);t.lineTo(n.x-n.w/2,n.y);t.closePath();t.fill();t.stroke();}
    else if(n.shape==='oval'){t.beginPath();t.ellipse(n.x,n.y,n.w/2,n.h/2,0,0,Math.PI*2);t.fill();t.stroke();}
    else{var r=n.r;t.beginPath();t.moveTo(n.x-n.w/2+r,n.y-n.h/2);t.lineTo(n.x+n.w/2-r,n.y-n.h/2);t.quadraticCurveTo(n.x+n.w/2,n.y-n.h/2,n.x+n.w/2,n.y-n.h/2+r);t.lineTo(n.x+n.w/2,n.y+n.h/2-r);t.quadraticCurveTo(n.x+n.w/2,n.y+n.h/2,n.x+n.w/2-r,n.y+n.h/2);t.lineTo(n.x-n.w/2+r,n.y+n.h/2);t.quadraticCurveTo(n.x-n.w/2,n.y+n.h/2,n.x-n.w/2,n.y+n.h/2-r);t.lineTo(n.x-n.w/2,n.y-n.h/2+r);t.quadraticCurveTo(n.x-n.w/2,n.y-n.h/2,n.x-n.w/2+r,n.y-n.h/2);t.closePath();t.fill();t.stroke();}
    t.restore();
    t.textAlign='center';t.textBaseline='middle';
    t.font='bold '+n.fs+'px sans-serif';t.fillStyle='#000000';
    t.fillText(n.name,n.x,n.zh?n.y-8:n.y);
    if(n.zh){t.font=(n.fs-2)+'px sans-serif';t.fillStyle='#666666';t.fillText(n.zh,n.x,n.y+10);}
  });
  
  var link=document.createElement('a');link.download='research_model.png';link.href=tc.toDataURL('image/png');link.click();
}

// Export SVG
function exportSVG(){
  var svg='<?xml version="1.0" encoding="UTF-8"?>\\n<svg xmlns="http://www.w3.org/2000/svg" width="'+W+'" height="'+H+'" viewBox="0 0 '+W+' '+H+'">\\n';
  var as=document.getElementById('arrowStyle').value;
  var ls=document.getElementById('lineStyle').value;
  
  // Arrow marker
  svg+='<defs><marker id="arrow" markerWidth="10" markerHeight="7" refX="10" refY="3.5" orient="auto"><polygon points="0 0, 10 3.5, 0 7" fill="#000"/></marker>';
  svg+='<marker id="arrowR" markerWidth="10" markerHeight="7" refX="0" refY="3.5" orient="auto"><polygon points="10 0, 0 3.5, 10 7" fill="#000"/></marker></defs>\\n';
  
  edges.forEach(function(e){
    var fn=nodes.find(function(n){return n.id===e.from;});var tn=nodes.find(function(n){return n.id===e.to;});
    if(!fn||!tn)return;
    var p1=ep(fn,e.fs),p2=ep(tn,e.ts);
    var marker='';
    if(as==='end')marker=' marker-end="url(#arrow)"';
    else if(as==='both')marker=' marker-end="url(#arrow)" marker-start="url(#arrowR)"';
    svg+='<line x1="'+p1.x.toFixed(1)+'" y1="'+p1.y.toFixed(1)+'" x2="'+p2.x.toFixed(1)+'" y2="'+p2.y.toFixed(1)+'" stroke="#000" stroke-width="2"'+(ls==='dashed'?' stroke-dasharray="8,4"':'')+marker+'/>\\n';
    if(e.label){var mx2=(p1.x+p2.x)/2,my2=(p1.y+p2.y)/2-14;svg+='<text x="'+mx2.toFixed(1)+'" y="'+my2.toFixed(1)+'" text-anchor="middle" dominant-baseline="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="#000">'+esc(e.label)+'</text>\\n';}
  });
  
  nodes.forEach(function(n){
    if(n.shape==='diamond')svg+='<polygon points="'+n.x+','+(n.y-n.h/2)+' '+(n.x+n.w/2)+','+n.y+' '+n.x+','+(n.y+n.h/2)+' '+(n.x-n.w/2)+','+n.y+'" fill="'+n.fill+'" stroke="#000" stroke-width="2"/>\\n';
    else if(n.shape==='oval')svg+='<ellipse cx="'+n.x+'" cy="'+n.y+'" rx="'+(n.w/2)+'" ry="'+(n.h/2)+'" fill="'+n.fill+'" stroke="#000" stroke-width="2"/>\\n';
    else svg+='<rect x="'+(n.x-n.w/2)+'" y="'+(n.y-n.h/2)+'" width="'+n.w+'" height="'+n.h+'" rx="'+n.r+'" fill="'+n.fill+'" stroke="#000" stroke-width="2"/>\\n';
    svg+='<text x="'+n.x+'" y="'+(n.zh?n.y-8:n.y)+'" text-anchor="middle" dominant-baseline="middle" font-size="'+n.fs+'" font-weight="bold" font-family="sans-serif" fill="#000">'+esc(n.name)+'</text>\\n';
    if(n.zh)svg+='<text x="'+n.x+'" y="'+(n.y+10)+'" text-anchor="middle" dominant-baseline="middle" font-size="'+(n.fs-2)+'" font-family="sans-serif" fill="#666">'+esc(n.zh)+'</text>\\n';
  });
  svg+='</svg>';
  var blob=new Blob([svg],{type:'image/svg+xml'});var a=document.createElement('a');a.download='research_model.svg';a.href=URL.createObjectURL(blob);a.click();
}

// Keyboard
document.addEventListener('keydown',function(e){
  if(e.key==='Delete'||e.key==='Backspace'){if(document.activeElement.tagName!=='INPUT')deleteSelected();}
  if(e.key==='Escape'){sel=null;showProps(null);redraw();}
});
</script>
</body>
</html>'''

with open(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\model_diagrammer.html','w',encoding='utf-8') as f:
    f.write(html)

import shutil
shutil.copy(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\model_diagrammer.html',r'C:\Users\Administrator\.openclaw\canvas\documents\theory-db\model_diagrammer.html')
print(f'Done! {len(html)} bytes')
