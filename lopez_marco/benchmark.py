"""Benchmark: interim Alpha-Beta vs final Alpha-Beta with Late Move Reductions.

Run:  python benchmark.py
Writes results.csv in the same folder as this file, no matter where it is run from.
Node counts, moves and scores are deterministic. Times change from machine to machine,
so each time is the median of REPEATS runs.
"""
import csv
import statistics
import time
from pathlib import Path

from mini_shogi import initial_state, legal_moves, make_move
from model_alpha_beta_interim import AlphaBeta
from model_alpha_beta_lmr import AlphaBetaLMR

DEPTHS = (3, 4, 5)
REPEATS = 5
OUTPUT = Path(__file__).resolve().parent / 'results.csv'


def positions():
    """Three fixed test positions: the start, then after 1 and 2 plies."""
    state = initial_state()
    yield 'initial', state
    for step in range(1, 3):
        state = make_move(state, list(legal_moves(state))[0])
        yield f'after_{step}_ply', state


def run(model, state, depth):
    times = []
    for _ in range(REPEATS):
        start = time.perf_counter()
        move, score = model.choose(state, depth)
        times.append(1000 * (time.perf_counter() - start))
    return move, score, statistics.median(times)


def main():
    rows = []
    for label, state in positions():
        for depth in DEPTHS:
            base_move = None
            for name, model in [('interim_alpha_beta', AlphaBeta()),
                                ('final_alpha_beta_lmr', AlphaBetaLMR())]:
                move, score, elapsed = run(model, state, depth)
                if base_move is None:
                    base_move = move
                row = dict(position=label, depth=depth, model=name, move=str(move), score=score,
                           nodes=model.nodes, time_ms_median=round(elapsed, 3),
                           cutoffs=model.cutoffs,
                           reductions=getattr(model, 'reductions', 0),
                           researches=getattr(model, 'researches', 0),
                           same_move_as_interim=(move == base_move))
                rows.append(row)
                print(row, flush=True)
    with open(OUTPUT, 'w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f'Wrote {OUTPUT}')


if __name__ == '__main__':
    main()
