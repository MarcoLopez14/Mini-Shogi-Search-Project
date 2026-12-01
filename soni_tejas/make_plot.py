"""Draws nodes_depth4.png from results.csv.

Run:  python benchmark.py   (first, to create results.csv)
      python make_plot.py
Needs matplotlib (pip install matplotlib). Nothing else in this folder needs it.
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'results.csv')))
labels = ['Start', 'After 1 ply', 'After 2 plies']
old = [int(r['nodes']) for r in rows if r['depth'] == '4' and r['model'] == 'interim_minimax']
new = [int(r['nodes']) for r in rows if r['depth'] == '4' and r['model'] == 'final_cached_minimax']

fig, ax = plt.subplots(figsize=(8, 4.6))
x = range(len(old))
ax.bar([i - 0.2 for i in x], old, 0.4, label='Interim Minimax')
ax.bar([i + 0.2 for i in x], new, 0.4, label='Final cached Minimax')
ax.set_xticks(list(x))
ax.set_xticklabels(labels)
ax.set_xlabel('Test position')
ax.set_ylabel('Nodes searched (recursive calls)')
ax.set_title('Tejas Soni: nodes searched at depth 4, interim vs final')
ax.legend()
fig.tight_layout()
fig.savefig(HERE / 'nodes_depth4.png', dpi=150)
print('Wrote', HERE / 'nodes_depth4.png')
