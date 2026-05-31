#!/usr/bin/env python3
with open(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\model_diagrammer.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()
for i, line in enumerate(lines):
    if 'top' in line.lower() and 'class' in line.lower():
        print(f'{i+1}: {line.strip()[:150]}')
    if 'alignN' in line or 'distH' in line:
        print(f'{i+1}: {line.strip()[:150]}')
    if 'onclick' in line and ('del' in line or 'clr' in line):
        print(f'{i+1}: {line.strip()[:150]}')
