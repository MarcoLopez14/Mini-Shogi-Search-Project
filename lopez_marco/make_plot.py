"""Draws nodes_by_depth.png from results.csv.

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
labels = {'initial': 'Start', 'after_1_ply': 'After 1 ply', 'after_2_ply': 'After 2 plies'}
depths = [4, 5]

fig, axes = plt.subplots(1, len(depths), figsize=(11, 4.6))
for ax, depth in zip(axes, depths):
    old = [int(r['nodes']) for r in rows if int(r['depth']) == depth and r['model'] == 'interim_alpha_beta']
    new = [int(r['nodes']) for r in rows if int(r['depth']) == depth and r['model'] == 'final_alpha_beta_lmr']
    x = range(len(old))
    ax.bar([i - 0.2 for i in x], old, 0.4, label='Interim Alpha-Beta')
    ax.bar([i + 0.2 for i in x], new, 0.4, label='Final Alpha-Beta + LMR')
    ax.set_xticks(list(x))
    ax.set_xticklabels(list(labels.values()))
    ax.set_xlabel('Test position')
    ax.set_ylabel('Nodes searched (recursive calls)')
    ax.set_title(f'Search depth {depth}')
    ax.legend()
fig.suptitle('Marco Lopez: nodes searched, interim vs final')
fig.tight_layout()
fig.savefig(HERE / 'nodes_by_depth.png', dpi=150)
print('Wrote', HERE / 'nodes_by_depth.png')
