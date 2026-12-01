"""Benchmark: interim Minimax vs final Minimax with a transposition table.

Run:  python benchmark.py
Writes results.csv in the same folder as this file, no matter where it is run from.
Node counts, cache hits, moves and scores are deterministic. Times change from machine
to machine, so each time is the median of REPEATS runs. The cache is cleared at the
start of every run (choose() does this by default), so no run starts with a warm cache.
"""
import csv
import statistics
import time
from pathlib import Path

from mini_shogi import initial_state, legal_moves, make_move
from model_minimax_interim import Minimax
from model_minimax_cache import CachedMinimax

DEPTHS = (3, 4)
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
            base = None
            for name, model in [('interim_minimax', Minimax()),
                                ('final_cached_minimax', CachedMinimax())]:
                move, score, elapsed = run(model, state, depth)
                if base is None:
                    base = (move, score)
                row = dict(position=label, depth=depth, model=name, move=str(move), score=score,
                           nodes=model.nodes, time_ms_median=round(elapsed, 3),
                           hits=getattr(model, 'hits', 0),
                           cache_entries=len(getattr(model, 'cache', {})),
                           same_move_and_score_as_interim=((move, score) == base))
                rows.append(row)
                print(row, flush=True)
    with open(OUTPUT, 'w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f'Wrote {OUTPUT}')


if __name__ == '__main__':
    main()
