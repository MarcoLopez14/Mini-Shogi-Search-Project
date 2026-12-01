"""Assignment 6: depth-limited Minimax with a transposition table.

Each cache entry stores an EXACT minimax value for one immutable game state,
remaining search depth, and root player's point of view. No alpha-beta bounds.
"""
from mini_shogi import initial_state, make_move, legal_moves, in_check, evaluate, board_text


class CachedMinimax:
    def __init__(self):
        self.cache = {}
        self.nodes = 0
        self.hits = 0

    def choose(self, state, depth=3, clear_cache=True):
        if depth < 1:
            raise ValueError('Depth must be at least 1')
        if clear_cache:
            self.cache.clear()
        self.nodes = self.hits = 0
        player = state.turn
        best_move, best_score = None, float('-inf')
        for move in legal_moves(state):
            score = self.search(make_move(state, move), depth - 1, player)
            if score > best_score:
                best_move, best_score = move, score
        if best_move is None:
            best_score = -100000 if in_check(state, player) else 0
        return best_move, best_score

    def search(self, state, depth, player):
        key = (state, depth, player)
        if key in self.cache:
            self.hits += 1
            return self.cache[key]
        self.nodes += 1
        if depth == 0:
            if in_check(state, state.turn) and not any(legal_moves(state)):
                score = -100000 if state.turn == player else 100000
            else:
                score = evaluate(state, player)
        else:
            moves = list(legal_moves(state))
            if not moves:
                if in_check(state, state.turn):
                    score = -100000 - depth if state.turn == player else 100000 + depth
                else:
                    score = 0
            elif state.turn == player:
                score = max(self.search(make_move(state, m), depth - 1, player) for m in moves)
            else:
                score = min(self.search(make_move(state, m), depth - 1, player) for m in moves)
        self.cache[key] = score
        return score


if __name__ == '__main__':
    model = CachedMinimax()
    move, score = model.choose(initial_state(), depth=3)
    print(board_text(initial_state()))
    print(f'Cached Minimax: move={move}, score={score}, nodes={model.nodes}, cache hits={model.hits}')
