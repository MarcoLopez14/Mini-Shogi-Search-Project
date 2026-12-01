"""Alpha-Beta search with capture/promotion-first move ordering."""
from mini_shogi import initial_state, make_move, legal_moves, in_check, evaluate, board_text, VALUES


def move_priority(state, move):
    if move.drop:
        return VALUES[move.drop] // 3
    target = state.board[move.dest[0]][move.dest[1]]
    capture_bonus = VALUES[target.kind] * 4 if target else 0
    return capture_bonus + (125 if move.promote else 0)


class AlphaBeta:
    def __init__(self):
        self.nodes = 0
        self.cutoffs = 0

    def choose(self, state, depth=3):
        if depth < 1:
            raise ValueError('Depth must be at least 1')
        self.nodes = 0
        self.cutoffs = 0
        root_player = state.turn
        moves = sorted(legal_moves(state), key=lambda m: move_priority(state, m), reverse=True)
        if not moves:
            return None, -100000 if in_check(state, root_player) else 0

        alpha = float('-inf')
        beta = float('inf')
        best_move = None
        best_score = float('-inf')
        for move in moves:
            score = self.search(make_move(state, move), depth - 1, root_player, alpha, beta)
            if score > best_score:
                best_score = score
                best_move = move
            alpha = max(alpha, best_score)
        return best_move, best_score

    def search(self, state, depth, root_player, alpha, beta):
        self.nodes += 1
        if depth == 0:
            if in_check(state, state.turn) and not any(legal_moves(state)):
                return -100000 if state.turn == root_player else 100000
            return evaluate(state, root_player)

        moves = sorted(legal_moves(state), key=lambda m: move_priority(state, m), reverse=True)
        if not moves:
            if in_check(state, state.turn):
                return -100000 - depth if state.turn == root_player else 100000 + depth
            return 0

        maximizing = state.turn == root_player
        best = float('-inf') if maximizing else float('inf')
        for move in moves:
            score = self.search(make_move(state, move), depth - 1, root_player, alpha, beta)
            if maximizing:
                best = max(best, score)
                alpha = max(alpha, best)
            else:
                best = min(best, score)
                beta = min(beta, best)
            if beta <= alpha:
                self.cutoffs += 1
                break
        return best


if __name__ == '__main__':
    state = initial_state()
    model = AlphaBeta()
    move, score = model.choose(state, depth=3)
    print(board_text(state))
    print(f'\nAlpha-Beta chose {move} with score {score}')
    print(f'Searched {model.nodes} nodes; pruning cutoffs: {model.cutoffs}')
