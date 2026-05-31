#!/usr/bin/env python3
with open(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\model_diagrammer.html', 'r', encoding='utf-8') as f:
    c = f.read()

old = """<button class="b g" onclick="alignN('top')">&#x2578;top</button>
<button class="b g" onclick="alignN('midH')">midH</button>
<button class="b g" onclick="alignN('bottom')">bot&#x257F;</button>
<button class="b g" onclick="alignN('left')">&#x257A;left</button>
<button class="b g" onclick="alignN('midV')">midV</button>
<button class="b g" onclick="alignN('right')">right&#x2579;</button>
<button class="b g" onclick="distH()">=H=</button>
<button class="b g" onclick="distV()">=V=</button>"""

new = """<button class="b g" onclick="alignN('midH')">\u5c45\u4e2d</button>
<button class="b g" onclick="alignN('midV')">\u4e2d\u7ebf</button>
<button class="b g" onclick="alignN('top')">\u4e0a\u5bf9\u9f50</button>
<button class="b g" onclick="alignN('bottom')">\u4e0b\u5bf9\u9f50</button>
<button class="b g" onclick="alignN('left')">\u5de6\u5bf9\u9f50</button>
<button class="b g" onclick="alignN('right')">\u53f3\u5bf9\u9f50</button>
<button class="b g" onclick="distH()">\u7b49\u8ddd\u6a2a</button>
<button class="b g" onclick="distV()">\u7b49\u8ddd\u7eb5</button>"""

c = c.replace(old, new)

with open(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\model_diagrammer.html', 'w', encoding='utf-8') as f:
    f.write(c)

import shutil
shutil.copy(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\model_diagrammer.html', r'C:\Users\Administrator\.openclaw\canvas\documents\theory-db\model_diagrammer.html')
print('Done!')
