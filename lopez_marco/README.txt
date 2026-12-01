Marco Lopez - CS 3368 Mini-Shogi final model (study/implementation package)

Python 3.10+; standard library only.

FILES
 mini_shogi.py              shared 5x5 Mini-Shogi game rules (from interim)
 model_alpha_beta_interim.py  unchanged interim Alpha-Beta baseline
 model_alpha_beta_lmr.py     final version: conservative Late Move Reduction
 benchmark.py               comparison using deterministic positions at depths 3 and 4
 results.csv                actual measured benchmark results (environment-dependent)
 test_model.py              legal-move and baseline comparison smoke tests

RUN
 Open terminal in lopez_marco/ folder:
    python model_alpha_beta_lmr.py
    python test_model.py
    python benchmark.py

CHANGE FROM INTERIM
 Only later-ranked quiet moves are initially searched one ply shallower.
 Search first 3 moves, checking positions, captures, promotions, and drops normally.
 If a reduced-depth search looks better than previous best, verify at full depth.
 This is a heuristic selective search, but it is NOT mathematically guaranteed to
 return the same exact Minimax score or move. Look at results.csv for differences.

METRICS
 nodes = number of uncached recursive search calls (not identical to board positions)
 cutoffs = Alpha-Beta cutoff events
 reductions = reduced-depth probes
 researches = full depth verifications after promising reduced probes
 time_ms = wall clock elapsed time and depends on your computer and load

LIMITATIONS
 The shared interim rules do not model repetitions or perpetual check.
 