#!/usr/bin/env python3
import json

with open(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\raw_papers.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

for journal in ['MISQ', 'ISR', 'JMIS', 'JAIS']:
    papers = data[journal]
    p = papers[0]
    
    inv = p.get('abstract_inverted_index') or {}
    words = []
    for w, positions in inv.items():
        for pos in positions:
            words.append((pos, w))
    words.sort()
    abstract = ' '.join(w for _, w in words[:60])
    
    print(f'=== {journal} (共{len(papers)}篇) ===')
    print(f'Title: {p.get("title", "N/A")}')
    print(f'Year: {p.get("publication_year")}')
    print(f'Citations: {p.get("cited_by_count")}')
    print(f'Abstract: {abstract}...')
    print()
