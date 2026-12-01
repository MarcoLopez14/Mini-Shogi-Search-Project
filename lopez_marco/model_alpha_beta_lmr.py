"""Assignment 6: Alpha-Beta plus a conservative late-move reduction.

Late quiet moves get a one-ply shallower probe. If that probe suggests
an improvement, the move is re-searched at full depth before acceptance.
This is a selective-search heuristic, so matching full search is not guaranteed.
"""
from mini_shogi import initial_state, make_move, legal_moves, in_check, evaluate, board_text, VALUES
from model_alpha_beta_interim import move_priority


class AlphaBetaLMR:
    def __init__(self, full_width_moves=3):
        self.full_width_moves = full_width_moves
        self.nodes = 0
        self.cutoffs = 0
        self.reductions = 0
        self.researches = 0

    def choose(self, state, depth=4):
        if depth < 1:
            raise ValueError('Depth must be at least 1')
        self.nodes = self.cutoffs = self.reductions = self.researches = 0
        player = state.turn
        moves = sorted(legal_moves(state), key=lambda m: move_priority(state, m), reverse=True)
        if not moves:
            return None, -100000 if in_check(state, player) else 0
        best_move, best_score = None, float('-inf')
        alpha, beta = float('-inf'), float('inf')
        for move in moves:
            score = self.search(make_move(state, move), depth - 1, player, alpha, beta)
            if score > best_score:
                best_move, best_score = move, score
            alpha = max(alpha, best_score)
        return best_move, best_score

    def search(self, state, depth, player, alpha, beta):
        self.nodes += 1
        if depth == 0:
            if in_check(state, state.turn) and not any(legal_moves(state)):
                return -100000 if state.turn == player else 100000
            return evaluate(state, player)

        moves = sorted(legal_moves(state), key=lambda m: move_priority(state, m), reverse=True)
        if not moves:
            if in_check(state, state.turn):
                return -100000 - depth if state.turn == player else 100000 + depth
            return 0

        maximizing = state.turn == player
        best = float('-inf') if maximizing else float('inf')
        # Do not reduce moves when currently in check, all evasions matter.
        checked = in_check(state, state.turn)
        for index, move in enumerate(moves):
            next_state = make_move(state, move)
            target = state.board[move.dest[0]][move.dest[1]] if not move.drop else None
            quiet = not move.promote and not move.drop and target is None
            # Keep tactical/check moves and early (high-priority) moves full depth.
            reduce = (depth >= 3 and index >= self.full_width_moves
                    and quiet and not checked and not in_check(next_state, next_state.turn))
            child_depth = depth - 2 if reduce else depth - 1
            if reduce:
                self.reductions += 1
            score = self.search(next_state, child_depth, player, alpha, beta)
            # Re-search promising candidates at full depth.
            if reduce and ((maximizing and score > best) or (not maximizing and score < best)):
                self.researches += 1
                score = self.search(next_state, depth - 1, player, alpha, beta)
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
    model = AlphaBetaLMR()
    move, score = model.choose(state, depth=4)
    print(board_text(state))
    print(f'LMR Alpha-Beta: move={move}, score={score}, nodes={model.nodes}')
    print(f'cutoffs={model.cutoffs}, reductions={model.reductions}, re-searches={model.researches}')
