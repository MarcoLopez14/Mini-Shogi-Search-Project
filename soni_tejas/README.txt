Tejas Soni - CS 3368 Mini-Shogi final model (study/implementation package)

Python 3.10+; standard library only.

FILES
 mini_shogi.py               shared 5x5 Mini-Shogi game rules (from interim)
 model_minimax_interim.py   unchanged interim Minimax baseline
 model_minimax_cache.py     final version: Minimax + transposition-table cache
 benchmark.py               comparison using deterministic positions at depths 3 and 4
 results.csv                actual measured benchmark results (environment-dependent)
 test_model.py              equality tests against original Minimax + warm cache

RUN
 Open terminal in soni_tejas/ folder:
    python model_minimax_cache.py
    python test_model.py
    python benchmark.py

CHANGE FROM INTERIM
 Store exact Minimax values in a Python dictionary keyed by (immutable full
 board state incl. hands/player turn, remaining search depth, root player).
 Check cache before recurring; avoid recomputing repeated positions.
 Entries are cleared for each independent choose() call by default.
 clear_cache=False allows safe reuse if you want to demonstrate warm-cache hits.

METRICS
 nodes = full Minimax evaluations performed, excluding cache hits
 hits = recursive calls answered directly from cache
 cache_entries = number of distinct cached (position,depth,root) keys
 time_ms = wall-clock elapsed time and depends on your computer and load

LIMITATIONS
 Caching adds hashing/memory overhead. At small depths it can be slower,
 even when it evaluates fewer nodes (look at results.csv).
 The shared interim rules do not model repetitions or perpetual check.
