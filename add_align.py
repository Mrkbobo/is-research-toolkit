#!/usr/bin/env python3
"""Add alignment features to diagrammer"""
with open(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\model_diagrammer.html', 'r', encoding='utf-8') as f:
    c = f.read()

# Add alignment buttons
old = '<button class="b" onclick="del()">\U0001f5d1\ufe0f</button>\n<button class="b" onclick="clr()">\u6e05\u7a7a</button>'
new = '''<div class="s"></div>
<button class="b" onclick="alignN('top')">\u2ael top</button>
<button class="b" onclick="alignN('midH')">-- mid</button>
<button class="b" onclick="alignN('bottom')">\u2aed bot</button>
<button class="b" onclick="alignN('left')">\u2ael left</button>
<button class="b" onclick="alignN('midV')">| mid</button>
<button class="b" onclick="alignN('right')">\u2aef right</button>
<button class="b" onclick="distH()">&lt;==&gt; gapH</button>
<button class="b" onclick="distV()">&lt;=&gt; gapV</button>
<div class="s"></div>
<button class="b" onclick="del()">\U0001f5d1\ufe0f</button>
<button class="b" onclick="clr()">\u6e05\u7a7a</button>'''

c = c.replace(old, new)

# Add alignment functions before last </script>
align_funcs = '''
var multiSel = [];

function alignN(mode) {
  var targets = multiSel.length > 1 ? multiSel : ns;
  if (targets.length < 2) return;
  if (mode === 'top') {
    var minY = Math.min.apply(null, targets.map(function(n){return n.y - n.h/2}));
    targets.forEach(function(n){n.y = minY + n.h/2;});
  } else if (mode === 'bottom') {
    var maxY = Math.max.apply(null, targets.map(function(n){return n.y + n.h/2}));
    targets.forEach(function(n){n.y = maxY - n.h/2;});
  } else if (mode === 'left') {
    var minX = Math.min.apply(null, targets.map(function(n){return n.x - n.w/2}));
    targets.forEach(function(n){n.x = minX + n.w/2;});
  } else if (mode === 'right') {
    var maxX = Math.max.apply(null, targets.map(function(n){return n.x + n.w/2}));
    targets.forEach(function(n){n.x = maxX - n.w/2;});
  } else if (mode === 'midH') {
    var avgY = 0; targets.forEach(function(n){avgY += n.y;}); avgY /= targets.length;
    targets.forEach(function(n){n.y = avgY;});
  } else if (mode === 'midV') {
    var avgX = 0; targets.forEach(function(n){avgX += n.x;}); avgX /= targets.length;
    targets.forEach(function(n){n.x = avgX;});
  }
  dr();
}

function distH() {
  var targets = multiSel.length > 1 ? multiSel : ns;
  if (targets.length < 3) return;
  targets.sort(function(a,b){return a.x - b.x;});
  var first = targets[0].x, last = targets[targets.length-1].x;
  var gap = (last - first) / (targets.length - 1);
  targets.forEach(function(n, i){n.x = first + gap * i;});
  dr();
}

function distV() {
  var targets = multiSel.length > 1 ? multiSel : ns;
  if (targets.length < 3) return;
  targets.sort(function(a,b){return a.y - b.y;});
  var first = targets[0].y, last = targets[targets.length-1].y;
  var gap = (last - first) / (targets.length - 1);
  targets.forEach(function(n, i){n.y = first + gap * i;});
  dr();
}
'''

last_script_end = c.rfind('</script>')
c = c[:last_script_end] + align_funcs + c[last_script_end:]

# Modify mousedown to support shift+click for multi-select
old_click = "  if(h){sel=h;drg=h;doff={x:mx-h.x,y:my-h.y};sp(h);dr();return;}"
new_click = """  if(h){
    if(e.shiftKey){
      var idx=multiSel.indexOf(h);
      if(idx>=0)multiSel.splice(idx,1);else multiSel.push(h);
      sel=h;drg=h;doff={x:mx-h.x,y:my-h.y};sp(h);dr();return;
    }
    sel=h;drg=h;doff={x:mx-h.x,y:my-h.y};multiSel=[h];sp(h);dr();return;
  }"""
c = c.replace(old_click, new_click)

# Reset multiSel on clear and escape
c = c.replace("ns=[];es=[];sel=null;sp(null);dr();", "ns=[];es=[];sel=null;multiSel=[];sp(null);dr();")
c = c.replace("sel=null;sp(null);dr();", "sel=null;multiSel=[];sp(null);dr();", 1)

# Highlight multi-selected nodes
c = c.replace(
    "if(s||tool==='line')",
    "var inMulti=multiSel.indexOf(n)>=0;if(s||inMulti||tool==='line')"
)
c = c.replace(
    "cx.fillStyle=s?'#a78bfa':'rgba(99,102,241,.4)'",
    "cx.fillStyle=(s||inMulti)?'#a78bfa':'rgba(99,102,241,.4)'"
)
c = c.replace(
    "cx.strokeStyle=s?'#a78bfa':n.sk",
    "cx.strokeStyle=s?'#a78bfa':(inMulti?'#818cf8':n.sk)"
)

with open(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\model_diagrammer.html', 'w', encoding='utf-8') as f:
    f.write(c)

import shutil
shutil.copy(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\model_diagrammer.html', r'C:\Users\Administrator\.openclaw\canvas\documents\theory-db\model_diagrammer.html')
print('Done! Alignment features added.')
