"""Run: python test_model.py"""
from mini_shogi import initial_state, legal_moves, make_move
from model_alpha_beta_interim import AlphaBeta
from model_alpha_beta_lmr import AlphaBetaLMR

state = initial_state()
for depth in (1, 2, 3, 4):
    old_move, old_score = AlphaBeta().choose(state, depth)
    new_move, new_score = AlphaBetaLMR().choose(state, depth)
    assert new_move in list(legal_moves(state))
    if depth <= 3:
        assert (new_move, new_score) == (old_move, old_score)
    print(f'depth {depth}: original={old_score}, LMR={new_score}, legal move OK')
state = make_move(state, list(legal_moves(state))[0])
assert AlphaBetaLMR().choose(state, 3)[1] == AlphaBeta().choose(state, 3)[1]
print('All Alpha-Beta LMR smoke tests passed.')
