"""Depth-limited Minimax: the baseline Mini-Shogi AI model."""
from mini_shogi import initial_state, make_move, legal_moves, in_check, evaluate, board_text


class Minimax:
    def __init__(self):
        self.nodes = 0

    def choose(self, state, depth=3):
        if depth < 1:
            raise ValueError('Depth must be at least 1')
        self.nodes = 0
        best_move = None
        best_score = float('-inf')
        root_player = state.turn

        for move in legal_moves(state):
            next_state = make_move(state, move)
            score = self.search(next_state, depth - 1, root_player)
            if score > best_score:
                best_score = score
                best_move = move

        if best_move is None:
            best_score = -100000 if in_check(state, root_player) else 0
        return best_move, best_score

    def search(self, state, depth, root_player):
        self.nodes += 1

        if depth == 0:
            if in_check(state, state.turn) and not any(legal_moves(state)):
                return -100000 if state.turn == root_player else 100000
            return evaluate(state, root_player)

        moves = list(legal_moves(state))
        if not moves:
            if in_check(state, state.turn):
                return -100000 - depth if state.turn == root_player else 100000 + depth
            return 0

        if state.turn == root_player:
            best = float('-inf')
            for move in moves:
                score = self.search(make_move(state, move), depth - 1, root_player)
                best = max(best, score)
        else:
            best = float('inf')
            for move in moves:
                score = self.search(make_move(state, move), depth - 1, root_player)
                best = min(best, score)
        return best


if __name__ == '__main__':
    state = initial_state()
    model = Minimax()
    move, score = model.choose(state, depth=3)
    print(board_text(state))
    print(f'\nMinimax chose {move} with score {score}')
    print(f'Searched {model.nodes} nodes')
