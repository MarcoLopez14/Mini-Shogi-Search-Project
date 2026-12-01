Marco Lopez - CS 3368 Final Model
Alpha-Beta search with Late Move Reductions (LMR) for 5x5 Mini-Shogi

SETUP
  Python 3.8 or newer. The models, tests and benchmark use only the standard library.
  Only make_plot.py needs an extra package:  pip install matplotlib

HOW TO RUN (from inside this folder)
  python model_alpha_beta_lmr.py   one depth-4 search from the starting position
  python test_model.py             checks legal moves and compares against the interim model
  python benchmark.py              runs both models, rewrites results.csv
  python make_plot.py              redraws nodes_by_depth.png from results.csv

FILES
  mini_shogi.py                 game rules shared with my teammate (board, moves, drops, promotion)
  model_alpha_beta_interim.py   interim model: Alpha-Beta with captures and promotions ordered first
  model_alpha_beta_lmr.py       final model: the interim search plus Late Move Reductions
  test_model.py                 smoke tests
  benchmark.py                  3 positions x depths 3, 4, 5, each timed 5 times (median kept)
  results.csv                   benchmark output
  make_plot.py                  bar chart of nodes searched
  nodes_by_depth.png            the chart used in the slides

WHAT CHANGED FROM THE INTERIM MODEL
  Moves are still sorted with captures and promotions first.
  When 3 or more plies remain, a quiet move ranked 4th or later is first searched
  one ply shallower than normal.
  If that shallow result beats the best score found so far at the node, the move is
  searched again at full depth before its score is used.
  Captures, promotions, drops, moves that give check, and all moves made while in
  check are never reduced.

WHAT TO EXPECT
  LMR is a heuristic. It searches fewer nodes, but it is not guaranteed to return the
  same move or score as full Alpha-Beta. results.csv has a same_move_as_interim column
  so the differences are visible. In my runs the move differed in 2 of the 6 tests at
  depths 4 and 5.

RESULT COLUMNS
  nodes        recursive search calls
  cutoffs      Alpha-Beta cutoffs
  reductions   moves first searched at reduced depth
  researches   reduced moves searched again at full depth
  time_ms_median   median wall-clock time of 5 runs; depends on the computer

DATA
  No external data set. The three test positions are generated in benchmark.py:
  the starting position, and the positions after the first legal move is played
  once and twice.

LIMITS
  The rules do not handle repetition or perpetual check.
