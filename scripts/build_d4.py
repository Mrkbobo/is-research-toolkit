#!/usr/bin/env python3
"""Build Model Diagrammer v4 - with alignment"""
import json

with open(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\variable_universe.json','r',encoding='utf-8') as f:
    vdb=json.load(f)
var_zh={k:v.get('name_zh','') for k,v in vdb['variables'].items()}

html = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>研究模型绘图器</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Microsoft YaHei',sans-serif;background:#0f172a;color:#e2e8f0;height:100vh;overflow:hidden;user-select:none}
.top{display:flex;align-items:center;gap:4px;padding:5px 10px;background:rgba(30,41,59,.95);border-bottom:1px solid rgba(255,255,255,.06);flex-wrap:wrap}
.top h1{font-size:.85rem;color:#a78bfa;margin-right:6px}
.b{padding:3px 8px;border-radius:4px;border:1px solid rgba(255,255,255,.1);background:rgba(255,255,255,.03);color:#e2e8f0;cursor:pointer;font-size:.72rem;white-space:nowrap}
.b:hover{background:rgba(167,139,250,.12);border-color:#a78bfa}
.b.a{background:rgba(99,102,241,.2);border-color:#6366f1}
.b.g{color:#6ee7b7;border-color:rgba(52,211,153,.3)}
.b.g:hover{background:rgba(52,211,153,.12)}
.s{width:1px;height:18px;background:rgba(255,255,255,.06);flex-shrink:0}
.l{font-size:.65rem;color:#64748b}
input,select{padding:2px 6px;border-radius:3px;border:1px solid rgba(255,255,255,.08);background:rgba(15,23,42,.8);color:#e2e8f0;font-size:.72rem}
.mid{display:flex;height:calc(100vh - 38px)}
.shapes{width:56px;background:rgba(20,27,45,.95);border-right:1px solid rgba(255,255,255,.04);display:flex;flex-direction:column;align-items:center;padding:8px 0;gap:6px}
.shapes .sh{width:40px;height:40px;border:1.5px dashed rgba(148,163,184,.3);border-radius:4px;cursor:grab;display:flex;align-items:center;justify-content:center;font-size:.6rem;color:#64748b;transition:all .1s}
.shapes .sh:hover{border-color:#a78bfa;background:rgba(99,102,241,.08)}
.shapes .sh:active{cursor:grabbing}
.cvs{flex:1;position:relative;overflow:hidden}
canvas{display:block}
.rp{width:190px;background:rgba(20,27,45,.95);border-left:1px solid rgba(255,255,255,.04);padding:8px;overflow-y:auto}
.rp h2{font-size:.72rem;color:#94a3b8;margin-bottom:6px}
.p{margin-bottom:6px}
.p label{display:block;font-size:.64rem;color:#475569;margin-bottom:1px}
.p input,.p select{width:100%}
</style>
</head>
<body>
<div class="top">
<h1>&#x1F4D0; 模型绘图器</h1>
<button class="b a" id="btnS" onclick="setTool('select')">&#x2196; 选择</button>
<button class="b" id="btnL" onclick="setTool('line')">&#x2197; 连线</button>
<div class="s"></div>
<span class="l">线条</span>
<select id="ls" onchange="redraw()"><option value="solid">实线</option><option value="dashed">虚线</option></select>
<span class="l">箭头</span>
<select id="as" onchange="redraw()"><option value="end">&#x2192;</option><option value="both">&#x2194;</option><option value="none">&#x2014;</option></select>
<div class="s"></div>
<button class="b g" onclick="alignN('top')">&#x2578;top</button>
<button class="b g" onclick="alignN('midH')">midH</button>
<button class="b g" onclick="alignN('bottom')">bot&#x257F;</button>
<button class="b g" onclick="alignN('left')">&#x257A;left</button>
<button class="b g" onclick="alignN('midV')">midV</button>
<button class="b g" onclick="alignN('right')">right&#x2579;</button>
<button class="b g" onclick="distH()">=H=</button>
<button class="b g" onclick="distV()">=V=</button>
<div class="s"></div>
<button class="b" onclick="del()">&#x1F5D1;</button>
<button class="b" onclick="clr()">清空</button>
<div class="s"></div>
<button class="b" style="border-color:#60a5fa" onclick="epng('white')">PNG白底</button>
<button class="b" style="border-color:#60a5fa" onclick="epng('clear')">PNG透明</button>
<button class="b" style="border-color:#60a5fa" onclick="esvg()">SVG</button>
</div>
<div class="mid">
<div class="shapes">
<div class="sh" draggable="true" ondragstart="ds(event,'rect')" title="矩形">&#x25AD;</div>
<div class="sh" draggable="true" ondragstart="ds(event,'diamond')" title="菱形">&#x25C7;</div>
<div class="sh" draggable="true" ondragstart="ds(event,'oval')" title="椭圆">&#x2B2D;</div>
</div>
<div class="cvs" id="cw"><canvas id="c"></canvas></div>
<div class="rp">
<h2>属性</h2>
<div id="pp"><p style="font-size:.68rem;color:#3f4f63">拖形状到画布<br>从边缘拉出连线<br>Shift+点击多选<br>对齐按钮对齐</p></div>
</div>
</div>
<script>
var vz='''+json.dumps(var_zh,ensure_ascii=False)+''';
var cv=document.getElementById('c'),cx=cv.getContext('2d'),wrap=document.getElementById('cw');
var W,H,ns=[],es=[],nid=0,tool='select',sel=null,multi=[],drg=null,doff={x:0,y:0};
var lsN=null,lining=false;

function rsz(){var r=wrap.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*2;cv.height=H*2;cv.style.width=W+'px';cv.style.height=H+'px';cx.setTransform(2,0,0,2,0,0);dr();}
window.onresize=rsz;rsz();

function setTool(t){tool=t;document.getElementById('btnS').className='b'+(t==='select'?' a':'');document.getElementById('btnL').className='b'+(t==='line'?' a':'');}

function mn(s,x,y,nm){return{id:++nid,s:s,x:x,y:y,w:130,h:48,n:nm||'',z:vz[nm]||'',f:'#fff',sk:'#1e293b',sw:2,cl:'#1e293b',cz:'#64748b',fs:12,r:6};}
function me(a,b,as,bs){return{id:++nid,a:a.id,b:b.id,as:as,bs:bs,l:''};}

function ep(n,s){
  if(s==='t')return{x:n.x,y:n.y-n.h/2};
  if(s==='b')return{x:n.x,y:n.y+n.h/2};
  if(s==='l')return{x:n.x-n.w/2,y:n.y};
  if(s==='r')return{x:n.x+n.w/2,y:n.y};
}

function cs(n,mx,my){
  var ps={t:{x:n.x,y:n.y-n.h/2},b:{x:n.x,y:n.y+n.h/2},l:{x:n.x-n.w/2,y:n.y},r:{x:n.x+n.w/2,y:n.y}};
  var best='t',bd=1e9;for(var s in ps){var d=Math.hypot(mx-ps[s].x,my-ps[s].y);if(d<bd){bd=d;best=s;}}return best;
}

function hit(mx,my){for(var i=ns.length-1;i>=0;i--){var n=ns[i];if(mx>=n.x-n.w/2&&mx<=n.x+n.w/2&&my>=n.y-n.h/2&&my<=n.y+n.h/2)return n;}return null;}

function ehit(mx,my){
  for(var i=es.length-1;i>=0;i--){
    var e=es[i],fn=ns.find(function(n){return n.id===e.a;}),tn=ns.find(function(n){return n.id===e.b;});
    if(!fn||!tn)continue;
    var p1=ep(fn,e.as),p2=ep(tn,e.bs),dx=p2.x-p1.x,dy=p2.y-p1.y,ln=Math.hypot(dx,dy);
    if(!ln)continue;
    var t=Math.max(0,Math.min(1,((mx-p1.x)*dx+(my-p1.y)*dy)/(ln*ln)));
    if(Math.hypot(mx-(p1.x+t*dx),my-(p1.y+t*dy))<10)return e;
  }return null;
}

function npr(mx,my){
  for(var i=ns.length-1;i>=0;i--){
    var n=ns[i],ss=['t','b','l','r'];
    for(var s of ss){var p=ep(n,s);if(Math.hypot(mx-p.x,my-p.y)<8)return{n:n,s:s,p:p};}
  }return null;
}

function ds(e,t){e.dataTransfer.setData('t',t);}
cv.addEventListener('dragover',function(e){e.preventDefault();});
cv.addEventListener('drop',function(e){
  e.preventDefault();var r=cv.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;
  var t=e.dataTransfer.getData('t');var nm=prompt('变量名:');if(!nm)return;
  var nd=mn(t,x,y,nm);ns.push(nd);sel=nd;multi=[nd];sp(nd);dr();
});

cv.addEventListener('mousedown',function(e){
  var r=cv.getBoundingClientRect(),mx=e.clientX-r.left,my=e.clientY-r.top;
  if(tool==='line'||tool==='select'){var pr=npr(mx,my);if(pr){lining=true;lsN=pr;return;}}
  var eh=ehit(mx,my);if(eh){sel=eh;sep(eh);dr();return;}
  var h=hit(mx,my);
  if(h){
    if(e.shiftKey){var idx=multi.indexOf(h);if(idx>=0)multi.splice(idx,1);else multi.push(h);sel=h;sp(h);dr();return;}
    sel=h;drg=h;doff={x:mx-h.x,y:my-h.y};multi=[h];sp(h);dr();return;
  }
  sel=null;multi=[];sp(null);dr();
});

cv.addEventListener('mousemove',function(e){
  var r=cv.getBoundingClientRect(),mx=e.clientX-r.left,my=e.clientY-r.top;
  if(lining){dr();cx.strokeStyle='#a78bfa';cx.lineWidth=2;cx.setLineDash([6,4]);var p=ep(lsN.n,lsN.s);cx.beginPath();cx.moveTo(p.x,p.y);cx.lineTo(mx,my);cx.stroke();cx.setLineDash([]);return;}
  if(drg){drg.x=mx-doff.x;drg.y=my-doff.y;dr();}
  var pr=npr(mx,my);cv.style.cursor=pr?'crosshair':hit(mx,my)?'move':'default';
});

cv.addEventListener('mouseup',function(e){
  if(lining){
    var r=cv.getBoundingClientRect(),mx=e.clientX-r.left,my=e.clientY-r.top;
    var ep2=npr(mx,my);
    if(ep2&&ep2.n.id!==lsN.n.id){var edge=me(lsN.n,ep2.n,lsN.s,ep2.s);var lb=prompt('系数 (可跳过):')||'';edge.l=lb;es.push(edge);sel=edge;sep(edge);}
    lining=false;lsN=null;dr();return;
  }
  drg=null;
});

cv.addEventListener('dblclick',function(e){
  var r=cv.getBoundingClientRect(),mx=e.clientX-r.left,my=e.clientY-r.top;
  var h=hit(mx,my);
  if(h){var nm=prompt('变量名:',h.n);if(nm){h.n=nm;h.z=vz[nm]||'';}sp(h);dr();return;}
  var nm=prompt('变量名:');if(!nm)return;var nd=mn('rect',mx,my,nm);ns.push(nd);sel=nd;multi=[nd];sp(nd);dr();
});

// Alignment
function alignN(mode){
  var t=multi.length>1?multi:ns;if(t.length<2)return;
  if(mode==='top'){var v=1e9;t.forEach(function(n){if(n.y-n.h/2<v)v=n.y-n.h/2;});t.forEach(function(n){n.y=v+n.h/2;});}
  else if(mode==='bottom'){var v=-1e9;t.forEach(function(n){if(n.y+n.h/2>v)v=n.y+n.h/2;});t.forEach(function(n){n.y=v-n.h/2;});}
  else if(mode==='left'){var v=1e9;t.forEach(function(n){if(n.x-n.w/2<v)v=n.x-n.w/2;});t.forEach(function(n){n.x=v+n.w/2;});}
  else if(mode==='right'){var v=-1e9;t.forEach(function(n){if(n.x+n.w/2>v)v=n.x+n.w/2;});t.forEach(function(n){n.x=v-n.w/2;});}
  else if(mode==='midH'){var a=0;t.forEach(function(n){a+=n.y;});a/=t.length;t.forEach(function(n){n.y=a;});}
  else if(mode==='midV'){var a=0;t.forEach(function(n){a+=n.x;});a/=t.length;t.forEach(function(n){n.x=a;});}
  dr();
}
function distH(){var t=multi.length>1?multi:ns;if(t.length<3)return;t.sort(function(a,b){return a.x-b.x;});var g=(t[t.length-1].x-t[0].x)/(t.length-1);t.forEach(function(n,i){n.x=t[0].x+g*i;});dr();}
function distV(){var t=multi.length>1?multi:ns;if(t.length<3)return;t.sort(function(a,b){return a.y-b.y;});var g=(t[t.length-1].y-t[0].y)/(t.length-1);t.forEach(function(n,i){n.y=t[0].y+g*i;});dr();}

// Drawing
function dr(){
  cx.clearRect(0,0,W,H);
  cx.strokeStyle='rgba(255,255,255,.02)';for(var x=0;x<W;x+=30){cx.beginPath();cx.moveTo(x,0);cx.lineTo(x,H);cx.stroke();}for(var y=0;y<H;y+=30){cx.beginPath();cx.moveTo(0,y);cx.lineTo(W,y);cx.stroke();}
  var asV=document.getElementById('as').value,lsV=document.getElementById('ls').value;
  es.forEach(function(e){
    var fn=ns.find(function(n){return n.id===e.a;}),tn=ns.find(function(n){return n.id===e.b;});
    if(!fn||!tn)return;var p1=ep(fn,e.as),p2=ep(tn,e.bs),s=e===sel;
    cx.strokeStyle=s?'#a78bfa':'#1e293b';cx.lineWidth=s?2.5:2;cx.setLineDash(lsV==='dashed'?[8,4]:[]);
    cx.beginPath();cx.moveTo(p1.x,p1.y);cx.lineTo(p2.x,p2.y);cx.stroke();cx.setLineDash([]);
    var an=Math.atan2(p2.y-p1.y,p2.x-p1.x);
    function aw(px,py,a){cx.fillStyle=cx.strokeStyle;cx.beginPath();cx.moveTo(px,py);cx.lineTo(px-11*Math.cos(a-.35),py-11*Math.sin(a-.35));cx.lineTo(px-11*Math.cos(a+.35),py-11*Math.sin(a+.35));cx.closePath();cx.fill();}
    if(asV==='end'||asV==='both')aw(p2.x,p2.y,an);if(asV==='both')aw(p1.x,p1.y,an+Math.PI);
    if(e.l){var mx2=(p1.x+p2.x)/2,my2=(p1.y+p2.y)/2-12;cx.font='bold 11px sans-serif';cx.textAlign='center';cx.textBaseline='middle';var tw=cx.measureText(e.l).width+8;cx.fillStyle='#fff';cx.fillRect(mx2-tw/2,my2-8,tw,16);cx.strokeStyle='#ddd';cx.lineWidth=1;cx.strokeRect(mx2-tw/2,my2-8,tw,16);cx.fillStyle='#1e293b';cx.fillText(e.l,mx2,my2);}
  });
  ns.forEach(function(n){
    var s=n===sel,inM=multi.indexOf(n)>=0;
    cx.save();if(s){cx.shadowColor='rgba(167,139,250,.3)';cx.shadowBlur=10;}
    cx.fillStyle=n.f;cx.strokeStyle=s?'#a78bfa':(inM?'#818cf8':n.sk);cx.lineWidth=s?3:(inM?2.5:n.sw);
    if(n.s==='diamond'){cx.beginPath();cx.moveTo(n.x,n.y-n.h/2);cx.lineTo(n.x+n.w/2,n.y);cx.lineTo(n.x,n.y+n.h/2);cx.lineTo(n.x-n.w/2,n.y);cx.closePath();cx.fill();cx.stroke();}
    else if(n.s==='oval'){cx.beginPath();cx.ellipse(n.x,n.y,n.w/2,n.h/2,0,0,Math.PI*2);cx.fill();cx.stroke();}
    else{var r=n.r;cx.beginPath();cx.moveTo(n.x-n.w/2+r,n.y-n.h/2);cx.lineTo(n.x+n.w/2-r,n.y-n.h/2);cx.quadraticCurveTo(n.x+n.w/2,n.y-n.h/2,n.x+n.w/2,n.y-n.h/2+r);cx.lineTo(n.x+n.w/2,n.y+n.h/2-r);cx.quadraticCurveTo(n.x+n.w/2,n.y+n.h/2,n.x+n.w/2-r,n.y+n.h/2);cx.lineTo(n.x-n.w/2+r,n.y+n.h/2);cx.quadraticCurveTo(n.x-n.w/2,n.y+n.h/2,n.x-n.w/2,n.y+n.h/2-r);cx.lineTo(n.x-n.w/2,n.y-n.h/2+r);cx.quadraticCurveTo(n.x-n.w/2,n.y-n.h/2,n.x-n.w/2+r,n.y-n.h/2);cx.closePath();cx.fill();cx.stroke();}
    cx.restore();
    cx.textAlign='center';cx.textBaseline='middle';cx.font='bold '+n.fs+'px sans-serif';cx.fillStyle=n.cl;
    cx.fillText(n.n,n.x,n.z?n.y-7:n.y);
    if(n.z){cx.font=(n.fs-2)+'px sans-serif';cx.fillStyle=n.cz;cx.fillText(n.z,n.x,n.y+9);}
    if(s||inM||tool==='line'){['t','b','l','r'].forEach(function(sd){var p=ep(n,sd);cx.beginPath();cx.arc(p.x,p.y,5,0,Math.PI*2);cx.fillStyle=(s||inM)?'#a78bfa':'rgba(99,102,241,.4)';cx.fill();cx.strokeStyle='#fff';cx.lineWidth=1.2;cx.stroke();});}
  });
}

function sp(n){
  if(!n){document.getElementById('pp').innerHTML='<p style="font-size:.68rem;color:#3f4f63">拖形状到画布<br>从边缘拉出连线<br>Shift+点击多选<br>点对齐按钮排列</p>';return;}
  var h='<div class="p"><label>变量名</label><input value="'+esc(n.n)+'" onchange="sel.n=this.value;dr()"></div>';
  h+='<div class="p"><label>中文名</label><input value="'+esc(n.z)+'" onchange="sel.z=this.value;dr()"></div>';
  h+='<div class="p"><label>形状</label><select onchange="sel.s=this.value;dr()">';
  [{v:'rect',l:'矩形'},{v:'diamond',l:'菱形'},{v:'oval',l:'椭圆'}].forEach(function(o){h+='<option value="'+o.v+'"'+(n.s===o.v?' selected':'')+'>'+o.l+'</option>';});
  h+='</select></div>';
  h+='<div class="p"><label>宽 '+n.w+'</label><input type="range" min="70" max="240" value="'+n.w+'" oninput="sel.w=+this.value;dr()"></div>';
  h+='<div class="p"><label>高 '+n.h+'</label><input type="range" min="28" max="100" value="'+n.h+'" oninput="sel.h=+this.value;dr()"></div>';
  h+='<div class="p"><label>边框</label><input type="color" value="'+n.sk+'" onchange="sel.sk=this.value;dr()"></div>';
  h+='<div class="p"><label>填充</label><input type="color" value="'+n.f+'" onchange="sel.f=this.value;dr()"></div>';
  h+='<div class="p"><label>字色</label><input type="color" value="'+n.cl+'" onchange="sel.cl=this.value;dr()"></div>';
  h+='<div class="p"><label>字号</label><input type="range" min="9" max="18" value="'+n.fs+'" oninput="sel.fs=+this.value;dr()"></div>';
  h+='<div class="p"><label>圆角</label><input type="range" min="0" max="18" value="'+n.r+'" oninput="sel.r=+this.value;dr()"></div>';
  h+='<br><button class="b" onclick="del()" style="width:100%;color:#fca5a5">删除</button>';
  document.getElementById('pp').innerHTML=h;
}
function sep(e){
  var h='<div class="p"><label>系数</label><input value="'+esc(e.l||'')+'" onchange="sel.l=this.value;dr()" placeholder="b=0.xx"></div>';
  h+='<div class="p"><label>起点</label><select onchange="sel.as=this.value;dr()">';['t','b','l','r'].forEach(function(s){h+='<option value="'+s+'"'+(e.as===s?' selected':'')+'>'+({t:'上',b:'下',l:'左',r:'右'})[s]+'</option>';});h+='</select></div>';
  h+='<div class="p"><label>终点</label><select onchange="sel.bs=this.value;dr()">';['t','b','l','r'].forEach(function(s){h+='<option value="'+s+'"'+(e.bs===s?' selected':'')+'>'+({t:'上',b:'下',l:'左',r:'右'})[s]+'</option>';});h+='</select></div>';
  h+='<br><button class="b" onclick="del()" style="width:100%;color:#fca5a5">删除</button>';
  document.getElementById('pp').innerHTML=h;
}
function esc(s){return(s||'').replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;');}

function del(){
  if(!sel)return;var i=ns.indexOf(sel);
  if(i>=0){ns.splice(i,1);es=es.filter(function(e){return e.a!==sel.id&&e.b!==sel.id;});multi=multi.filter(function(n){return n!==sel;});}
  else{i=es.indexOf(sel);if(i>=0)es.splice(i,1);}
  sel=null;sp(null);dr();
}
function clr(){if(confirm('清空？')){ns=[];es=[];sel=null;multi=[];sp(null);dr();}}

function epng(bg){
  var tc=document.createElement('canvas');tc.width=W*3;tc.height=H*3;var t=tc.getContext('2d');t.scale(3,3);
  if(bg==='white'){t.fillStyle='#fff';t.fillRect(0,0,W,H);}
  var asV=document.getElementById('as').value,lsV=document.getElementById('ls').value;
  es.forEach(function(e){
    var fn=ns.find(function(n){return n.id===e.a;}),tn=ns.find(function(n){return n.id===e.b;});
    if(!fn||!tn)return;var p1=ep(fn,e.as),p2=ep(tn,e.bs);
    t.strokeStyle='#000';t.lineWidth=2;t.setLineDash(lsV==='dashed'?[8,4]:[]);t.beginPath();t.moveTo(p1.x,p1.y);t.lineTo(p2.x,p2.y);t.stroke();t.setLineDash([]);
    var an=Math.atan2(p2.y-p1.y,p2.x-p1.x);
    function aw(px,py,a){t.fillStyle='#000';t.beginPath();t.moveTo(px,py);t.lineTo(px-11*Math.cos(a-.35),py-11*Math.sin(a-.35));t.lineTo(px-11*Math.cos(a+.35),py-11*Math.sin(a+.35));t.closePath();t.fill();}
    if(asV==='end'||asV==='both')aw(p2.x,p2.y,an);if(asV==='both')aw(p1.x,p1.y,an+Math.PI);
    if(e.l){var mx2=(p1.x+p2.x)/2,my2=(p1.y+p2.y)/2-12;t.font='bold 11px sans-serif';t.textAlign='center';t.textBaseline='middle';t.fillStyle='#000';t.fillText(e.l,mx2,my2);}
  });
  ns.forEach(function(n){
    t.save();t.fillStyle=n.f;t.strokeStyle='#000';t.lineWidth=2;
    if(n.s==='diamond'){t.beginPath();t.moveTo(n.x,n.y-n.h/2);t.lineTo(n.x+n.w/2,n.y);t.lineTo(n.x,n.y+n.h/2);t.lineTo(n.x-n.w/2,n.y);t.closePath();t.fill();t.stroke();}
    else if(n.s==='oval'){t.beginPath();t.ellipse(n.x,n.y,n.w/2,n.h/2,0,0,Math.PI*2);t.fill();t.stroke();}
    else{var r=n.r;t.beginPath();t.moveTo(n.x-n.w/2+r,n.y-n.h/2);t.lineTo(n.x+n.w/2-r,n.y-n.h/2);t.quadraticCurveTo(n.x+n.w/2,n.y-n.h/2,n.x+n.w/2,n.y-n.h/2+r);t.lineTo(n.x+n.w/2,n.y+n.h/2-r);t.quadraticCurveTo(n.x+n.w/2,n.y+n.h/2,n.x+n.w/2-r,n.y+n.h/2);t.lineTo(n.x-n.w/2+r,n.y+n.h/2);t.quadraticCurveTo(n.x-n.w/2,n.y+n.h/2,n.x-n.w/2,n.y+n.h/2-r);t.lineTo(n.x-n.w/2,n.y-n.h/2+r);t.quadraticCurveTo(n.x-n.w/2,n.y-n.h/2,n.x-n.w/2+r,n.y-n.h/2);t.closePath();t.fill();t.stroke();}
    t.restore();t.textAlign='center';t.textBaseline='middle';t.font='bold '+n.fs+'px sans-serif';t.fillStyle='#000';t.fillText(n.n,n.x,n.z?n.y-7:n.y);
    if(n.z){t.font=(n.fs-2)+'px sans-serif';t.fillStyle='#666';t.fillText(n.z,n.x,n.y+9);}
  });
  var a=document.createElement('a');a.download='model.png';a.href=tc.toDataURL('image/png');a.click();
}

function esvg(){
  var s='<?xml version="1.0" encoding="UTF-8"?>\\n<svg xmlns="http://www.w3.org/2000/svg" width="'+W+'" height="'+H+'" viewBox="0 0 '+W+' '+H+'">\\n';
  s+='<defs><marker id="a" markerWidth="10" markerHeight="7" refX="10" refY="3.5" orient="auto"><polygon points="0 0,10 3.5,0 7" fill="#000"/></marker><marker id="ar" markerWidth="10" markerHeight="7" refX="0" refY="3.5" orient="auto"><polygon points="10 0,0 3.5,10 7" fill="#000"/></marker></defs>\\n';
  var asV=document.getElementById('as').value,lsV=document.getElementById('ls').value;
  es.forEach(function(e){
    var fn=ns.find(function(n){return n.id===e.a;}),tn=ns.find(function(n){return n.id===e.b;});
    if(!fn||!tn)return;var p1=ep(fn,e.as),p2=ep(tn,e.bs);
    var mk='';if(asV==='end')mk=' marker-end="url(#a)"';else if(asV==='both')mk=' marker-end="url(#a)" marker-start="url(#ar)"';
    s+='<line x1="'+p1.x.toFixed(1)+'" y1="'+p1.y.toFixed(1)+'" x2="'+p2.x.toFixed(1)+'" y2="'+p2.y.toFixed(1)+'" stroke="#000" stroke-width="2"'+(lsV==='dashed'?' stroke-dasharray="8,4"':'')+mk+'/>\\n';
    if(e.l){var mx2=(p1.x+p2.x)/2,my2=(p1.y+p2.y)/2-12;s+='<text x="'+mx2.toFixed(1)+'" y="'+my2.toFixed(1)+'" text-anchor="middle" dominant-baseline="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="#000">'+esc(e.l)+'</text>\\n';}
  });
  ns.forEach(function(n){
    if(n.s==='diamond')s+='<polygon points="'+n.x+','+(n.y-n.h/2)+' '+(n.x+n.w/2)+','+n.y+' '+n.x+','+(n.y+n.h/2)+' '+(n.x-n.w/2)+','+n.y+'" fill="'+n.f+'" stroke="#000" stroke-width="2"/>\\n';
    else if(n.s==='oval')s+='<ellipse cx="'+n.x+'" cy="'+n.y+'" rx="'+(n.w/2)+'" ry="'+(n.h/2)+'" fill="'+n.f+'" stroke="#000" stroke-width="2"/>\\n';
    else s+='<rect x="'+(n.x-n.w/2)+'" y="'+(n.y-n.h/2)+'" width="'+n.w+'" height="'+n.h+'" rx="'+n.r+'" fill="'+n.f+'" stroke="#000" stroke-width="2"/>\\n';
    s+='<text x="'+n.x+'" y="'+(n.z?n.y-7:n.y)+'" text-anchor="middle" dominant-baseline="middle" font-size="'+n.fs+'" font-weight="bold" font-family="sans-serif" fill="#000">'+esc(n.n)+'</text>\\n';
    if(n.z)s+='<text x="'+n.x+'" y="'+(n.y+9)+'" text-anchor="middle" dominant-baseline="middle" font-size="'+(n.fs-2)+'" font-family="sans-serif" fill="#666">'+esc(n.z)+'</text>\\n';
  });
  s+='</svg>';var blob=new Blob([s],{type:'image/svg+xml'});var a=document.createElement('a');a.download='model.svg';a.href=URL.createObjectURL(blob);a.click();
}

document.addEventListener('keydown',function(e){if((e.key==='Delete'||e.key==='Backspace')&&document.activeElement.tagName!=='INPUT')del();if(e.key==='Escape'){sel=null;multi=[];sp(null);dr();}});
</script>
</body>
</html>'''

with open(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\model_diagrammer.html','w',encoding='utf-8') as f:
    f.write(html)

import shutil
shutil.copy(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\model_diagrammer.html',r'C:\Users\Administrator\.openclaw\canvas\documents\theory-db\model_diagrammer.html')
print(f'Done! {len(html)} bytes')
