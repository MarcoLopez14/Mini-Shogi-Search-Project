"""Run: python test_model.py"""
from mini_shogi import initial_state, legal_moves, make_move
from model_minimax_interim import Minimax
from model_minimax_cache import CachedMinimax

state = initial_state()
for index in range(3):
    for depth in (1, 2, 3, 4):
        before = Minimax().choose(state, depth)
        model = CachedMinimax()
        after = model.choose(state, depth)
        assert before == after, (index, depth, before, after)
        model.choose(state, depth, clear_cache=False)
        assert model.hits > 0, 'Cache should hit on warm repeat'
        print(f'position {index}, depth {depth}: exact Minimax score and move, {len(model.cache)} entries')
    state = make_move(state, list(legal_moves(state))[0])
print('All Cached Minimax tests passed.')
