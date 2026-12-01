"""Reproducible benchmark: run `python benchmark.py` in this folder."""
import csv
import time
from mini_shogi import initial_state, legal_moves, make_move
from model_alpha_beta_interim import AlphaBeta
from model_alpha_beta_lmr import AlphaBetaLMR


def positions():
    state = initial_state()
    yield 'initial', state
    for step in range(1, 3):
        state = make_move(state, list(legal_moves(state))[0])
        yield f'after_{step}_ply', state


rows = []
for label, state in positions():
    for depth in (3, 4):
        for name, model in [('interim_alpha_beta', AlphaBeta()), ('final_alpha_beta_lmr', AlphaBetaLMR())]:
            start = time.perf_counter()
            move, score = model.choose(state, depth)
            elapsed = 1000 * (time.perf_counter() - start)
            row = dict(position=label, depth=depth, model=name, move=str(move), score=score,
                       nodes=model.nodes, time_ms=round(elapsed, 3), cutoffs=model.cutoffs,
                       reductions=getattr(model, 'reductions', 0), researches=getattr(model, 'researches', 0))
            rows.append(row)
            print(row, flush=True)
with open('results.csv', 'w', newline='') as file:
    writer = csv.DictWriter(file, fieldnames=rows[0].keys())
    writer.writeheader(); writer.writerows(rows)
