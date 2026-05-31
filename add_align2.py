#!/usr/bin/env python3
"""Add alignment features to diagrammer"""
with open(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\model_diagrammer.html', 'r', encoding='utf-8') as f:
    c = f.read()

# Find the toolbar section and add alignment buttons before delete/clear
old = 'onclick="del()">&#x1F5D1;&#xFE0F;</button>\n<button class="b" onclick="clr()">'
new = 'onclick="alignN(\'top\')">top</button>\n<button class="b" onclick="alignN(\'midH\')">midH</button>\n<button class="b" onclick="alignN(\'bottom\')">bot</button>\n<button class="b" onclick="alignN(\'left\')">left</button>\n<button class="b" onclick="alignN(\'midV\')">midV</button>\n<button class="b" onclick="alignN(\'right\')">right</button>\n<button class="b" onclick="distH()">=H=</button>\n<button class="b" onclick="distV()">=V=</button>\n<div class="s"></div>\n<button class="b" onclick="del()">&#x1F5D1;&#xFE0F;</button>\n<button class="b" onclick="clr()">'
c = c.replace(old, new, 1)

# Add alignment functions and multiSel before last </script>
funcs = """
var multiSel = [];

function alignN(mode) {
  var targets = multiSel.length > 1 ? multiSel : ns;
  if (targets.length < 2) return;
  if (mode === 'top') {
    var v = Math.min.apply(null, targets.map(function(n){return n.y - n.h/2}));
    targets.forEach(function(n){n.y = v + n.h/2;});
  } else if (mode === 'bottom') {
    var v = Math.max.apply(null, targets.map(function(n){return n.y + n.h/2}));
    targets.forEach(function(n){n.y = v - n.h/2;});
  } else if (mode === 'left') {
    var v = Math.min.apply(null, targets.map(function(n){return n.x - n.w/2}));
    targets.forEach(function(n){n.x = v + n.w/2;});
  } else if (mode === 'right') {
    var v = Math.max.apply(null, targets.map(function(n){return n.x + n.w/2}));
    targets.forEach(function(n){n.x = v - n.w/2;});
  } else if (mode === 'midH') {
    var a = 0; targets.forEach(function(n){a += n.y;}); a /= targets.length;
    targets.forEach(function(n){n.y = a;});
  } else if (mode === 'midV') {
    var a = 0; targets.forEach(function(n){a += n.x;}); a /= targets.length;
    targets.forEach(function(n){n.x = a;});
  }
  dr();
}

function distH() {
  var t = multiSel.length > 1 ? multiSel : ns;
  if (t.length < 3) return;
  t.sort(function(a,b){return a.x - b.x;});
  var gap = (t[t.length-1].x - t[0].x) / (t.length - 1);
  t.forEach(function(n, i){n.x = t[0].x + gap * i;});
  dr();
}

function distV() {
  var t = multiSel.length > 1 ? multiSel : ns;
  if (t.length < 3) return;
  t.sort(function(a,b){return a.y - b.y;});
  var gap = (t[t.length-1].y - t[0].y) / (t.length - 1);
  t.forEach(function(n, i){n.y = t[0].y + gap * i;});
  dr();
}
"""

idx = c.rfind('</script>')
c = c[:idx] + funcs + c[idx:]

# Add shift+click multi-select to mousedown
old2 = "  if(h){sel=h;drg=h;doff={x:mx-h.x,y:my-h.y};sp(h);dr();return;}"
new2 = """  if(h){
    if(e.shiftKey){
      var idx2=multiSel.indexOf(h);
      if(idx2>=0)multiSel.splice(idx2,1);else multiSel.push(h);
      sel=h;sp(h);dr();return;
    }
    sel=h;drg=h;doff={x:mx-h.x,y:my-h.y};multiSel=[h];sp(h);dr();return;
  }"""
c = c.replace(old2, new2, 1)

# Reset multiSel on clear/escape
c = c.replace("ns=[];es=[];sel=null;sp(null);dr();", "ns=[];es=[];sel=null;multiSel=[];sp(null);dr();")

# Update escape handler
old_esc = "if(e.key==='Escape'){sel=null;sp(null);dr();}"
new_esc = "if(e.key==='Escape'){sel=null;multiSel=[];sp(null);dr();}"
if old_esc in c:
    c = c.replace(old_esc, new_esc)
else:
    # Try to find and replace the pattern
    c = c.replace("sp(null);dr();}", "multiSel=[];sp(null);dr();}")

# Highlight multi-selected nodes in draw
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
print('Done! Alignment + multi-select added.')
