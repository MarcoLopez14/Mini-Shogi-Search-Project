Tejas Soni - CS 3368 Final Model
Minimax search with a transposition table for 5x5 Mini-Shogi

SETUP
  Python 3.8 or newer. The models, tests and benchmark use only the standard library.
  Only make_plot.py needs an extra package:  pip install matplotlib

HOW TO RUN (from inside this folder)
  python model_minimax_cache.py   one depth-3 search from the starting position
  python test_model.py            checks the cached model returns the same move and score as the interim model
  python benchmark.py             runs both models, rewrites results.csv
  python make_plot.py             redraws nodes_depth4.png from results.csv

FILES
  mini_shogi.py              game rules shared with my teammate (board, moves, drops, promotion)
  model_minimax_interim.py   interim model: depth-limited Minimax
  model_minimax_cache.py     final model: the same Minimax plus a transposition table
  test_model.py              equality tests at depths 1 to 4 on three positions
  benchmark.py               3 positions x depths 3 and 4, each timed 5 times (median kept)
  results.csv                benchmark output
  make_plot.py               bar chart of nodes searched
  nodes_depth4.png           the chart used in the slides

WHAT CHANGED FROM THE INTERIM MODEL
  The interim Minimax searched the same position again every time a different move
  order reached it. The final model keeps a Python dictionary of scores it has
  already computed. The key is (full game state, remaining depth, root player).
  The game state includes the board, both hands and the side to move.
  Before searching a position the model looks it up. On a hit it returns the stored
  score. On a miss it searches the position and stores the result.
  Only exact Minimax values are stored, so the move and score do not change.
  The dictionary is cleared at the start of each choose() call unless
  clear_cache=False is passed.

RESULT COLUMNS
  nodes            positions actually searched (cache hits are not counted)
  hits             lookups answered from the dictionary
  cache_entries    entries stored at the end of the search
  time_ms_median   median wall-clock time of 5 runs; depends on the computer

DATA
  No external data set. The three test positions are generated in benchmark.py:
  the starting position, and the positions after the first legal move is played
  once and twice.

LIMITS
  The dictionary costs memory and hashing time. At depth 3 the cached model searches
  about a third fewer nodes but is not reliably faster.
  The rules do not handle repetition or perpetual check.
