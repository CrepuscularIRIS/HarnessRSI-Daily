#!/usr/bin/env python3
"""selection-035 追加审计：海报数字 ↔ SOURCE.md 数字表 双向核对。
(a) 海报可见文本里的每个数字记号，都要能在 SOURCE.md 里找到（节号 / 图表号 / 论文 ID / 日期 / 期号除外）；
(b) SOURCE.md"数字表"第二列里的每个数字记号，都要出现在海报可见文本里（没上海报的读数应写在"未上海报"一节，而不是数字表）。
Usage: python3 assets/qa_numbers.py   （在 reel/<pid>/ 下；读 SOURCE.md 与 poster.html）
"""
import re, pathlib, sys, html as hm
pid = pathlib.Path('.').resolve().name
src = pathlib.Path('SOURCE.md').read_text(encoding='utf-8')
h = pathlib.Path('poster.html').read_text(encoding='utf-8')
vis = hm.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<style>.*?</style>', ' ', h, flags=re.S)))
vis = re.sub(r'\s+', ' ', vis)
NUM = r'\d+(?:[.,]\d+)*'
def toks(s): return re.findall(NUM, s)
# ---- (a) 海报 → SOURCE ----
skip_ctx = re.compile(r'(§\s*|Figure\s*|Table\s*|arXiv\s*|SELECTION-|\bv\s*)$')
a_bad = []
for m in re.finditer(NUM, vis):
    ctx = vis[max(0, m.start() - 12):m.start()]
    if skip_ctx.search(ctx): continue
    t = m.group(0)
    if t in ('2612', '17171', '16674', '14007', '2026', '12', '10', '08', '11', '035') and (t.startswith('26') or t in ('035',)): continue
    if t not in src: a_bad.append(t)
# ---- (b) SOURCE 数字表 → 海报 ----
tbl = src[src.index('## 数字表'):src.index('## 主张表')]
rows = [l for l in tbl.splitlines() if l.startswith('|') and not l.startswith('|---') and '海报位置与写法' not in l]
b_bad = []
for l in rows:
    cols = [c.strip() for c in l.strip().strip('|').split('|')]
    for t in toks(cols[1]):
        if t not in vis: b_bad.append((cols[0], t))
print({'pid': pid, 'poster_numbers_unsourced': sorted(set(a_bad)), 'number_table_rows': len(rows), 'table_numbers_missing_on_poster': b_bad})
sys.exit(1 if a_bad or b_bad else 0)
