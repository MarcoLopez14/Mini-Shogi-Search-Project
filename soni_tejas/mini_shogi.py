"""Mini-Shogi game rules shared by both search models.

5x5 board, legal moves, captures, promotion, and piece drops.
Repetition and perpetual check are not handled in this interim version.
"""
from __future__ import annotations  # lets the type hints below load on Python 3.8 and 3.9 too

from dataclasses import dataclass

BOARD_SIZE = 5
VALUES = {
    'P': 100, 'S': 350, 'G': 500, 'B': 650, 'R': 800, 'K': 20000,
    '+P': 500, '+S': 500, '+B': 800, '+R': 1000,
}
PROMOTIONS = {'P': '+P', 'S': '+S', 'B': '+B', 'R': '+R'}
GOLD = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, 0)]
SILVER = [(-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 1)]
KING = [(r, c) for r in (-1, 0, 1) for c in (-1, 0, 1) if (r, c) != (0, 0)]
ROOK = [(-1, 0), (1, 0), (0, -1), (0, 1)]
BISHOP = [(-1, -1), (-1, 1), (1, -1), (1, 1)]


@dataclass(frozen=True)
class Piece:
    owner: int  # 1 = black (bottom); -1 = white (top)
    kind: str


@dataclass(frozen=True)
class Move:
    src: tuple[int, int] | None
    dest: tuple[int, int]
    promote: bool = False
    drop: str | None = None

    def __str__(self):
        if self.drop:
            return f'{self.drop}*{self.dest}'
        return f'{self.src}->{self.dest}' + ('+' if self.promote else '')


@dataclass(frozen=True)
class State:
    board: tuple
    black_hand: tuple = ()
    white_hand: tuple = ()
    turn: int = 1


def initial_state():
    board = [[None] * BOARD_SIZE for _ in range(BOARD_SIZE)]
    for col, kind in enumerate(['K', 'G', 'S', 'B', 'R']):
        board[0][col] = Piece(-1, kind)
    board[1][0] = Piece(-1, 'P')
    board[3][4] = Piece(1, 'P')
    for col, kind in enumerate(['R', 'B', 'S', 'G', 'K']):
        board[4][col] = Piece(1, kind)
    return State(tuple(tuple(row) for row in board))


def inside(row, col):
    return 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE


def movement(piece):
    forward = -piece.owner
    kind = piece.kind
    if kind in ('G', '+P', '+S'):
        return [(r * piece.owner, c) for r, c in GOLD], []
    if kind == 'S':
        return [(r * piece.owner, c) for r, c in SILVER], []
    if kind == 'P':
        return [(forward, 0)], []
    if kind == 'K':
        return KING, []
    if kind == 'B':
        return [], BISHOP
    if kind == 'R':
        return [], ROOK
    if kind == '+B':
        return ROOK, BISHOP
    if kind == '+R':
        return BISHOP, ROOK
    raise ValueError(f'Unknown piece: {kind}')


def targets(board, row, col, piece):
    steps, slides = movement(piece)
    for dr, dc in steps:
        r, c = row + dr, col + dc
        if inside(r, c) and (board[r][c] is None or board[r][c].owner != piece.owner):
            yield r, c

    for dr, dc in slides:
        r, c = row + dr, col + dc
        while inside(r, c):
            other = board[r][c]
            if other is not None and other.owner == piece.owner:
                break
            yield r, c
            if other is not None:
                break
            r, c = r + dr, c + dc


def king_position(state, owner):
    for r, row in enumerate(state.board):
        for c, piece in enumerate(row):
            if piece and piece.owner == owner and piece.kind == 'K':
                return r, c
    return None


def in_check(state, owner):
    king = king_position(state, owner)
    if king is None:
        return True
    for r, row in enumerate(state.board):
        for c, piece in enumerate(row):
            if piece and piece.owner == -owner and king in targets(state.board, r, c, piece):
                return True
    return False


def make_move(state, move):
    board = [list(row) for row in state.board]
    black_hand = list(state.black_hand)
    white_hand = list(state.white_hand)
    hand = black_hand if state.turn == 1 else white_hand
    r, c = move.dest

    if move.drop:
        if move.drop not in hand or board[r][c] is not None:
            raise ValueError('Invalid drop')
        hand.remove(move.drop)
        board[r][c] = Piece(state.turn, move.drop)
    else:
        if move.src is None:
            raise ValueError('Missing source square')
        sr, sc = move.src
        piece = board[sr][sc]
        if piece is None or piece.owner != state.turn:
            raise ValueError('Invalid starting square')
        captured = board[r][c]
        if captured:
            if captured.kind == 'K':
                raise ValueError('Kings are not directly captured')
            hand.append(captured.kind.replace('+', ''))
        board[sr][sc] = None
        kind = PROMOTIONS[piece.kind] if move.promote else piece.kind
        board[r][c] = Piece(state.turn, kind)

    return State(
        tuple(tuple(row) for row in board),
        tuple(sorted(black_hand)),
        tuple(sorted(white_hand)),
        -state.turn,
    )


def possible_moves(state):
    player = state.turn
    hand = state.black_hand if player == 1 else state.white_hand
    last_row = 0 if player == 1 else 4

    for r, row in enumerate(state.board):
        for c, piece in enumerate(row):
            if piece is None or piece.owner != player:
                continue
            for nr, nc in targets(state.board, r, c, piece):
                other = state.board[nr][nc]
                if other and other.kind == 'K':
                    continue
                in_zone = r == last_row or nr == last_row
                if piece.kind in PROMOTIONS and in_zone:
                    yield Move((r, c), (nr, nc), promote=True)
                    if piece.kind == 'P' and nr == last_row:
                        continue
                yield Move((r, c), (nr, nc))

    for kind in sorted(set(hand)):
        for r in range(BOARD_SIZE):
            for c in range(BOARD_SIZE):
                if state.board[r][c] is not None:
                    continue
                if kind == 'P':
                    if r == last_row:
                        continue
                    same_file = any(
                        state.board[rr][c] is not None
                        and state.board[rr][c].owner == player
                        and state.board[rr][c].kind == 'P'
                        for rr in range(BOARD_SIZE)
                    )
                    if same_file:
                        continue
                yield Move(None, (r, c), drop=kind)


def legal_moves(state):
    for move in possible_moves(state):
        next_state = make_move(state, move)
        if in_check(next_state, state.turn):
            continue
        # Mini-Shogi forbids an immediate mate caused by dropping a pawn.
        if move.drop == 'P' and in_check(next_state, -state.turn):
            if not any(legal_moves(next_state)):
                continue
        yield move


def evaluate(state, player):
    score = 0
    for r, row in enumerate(state.board):
        for c, piece in enumerate(row):
            if piece:
                center_bonus = (4 - abs(r - 2) - abs(c - 2)) * 3
                score += (VALUES[piece.kind] + center_bonus) * piece.owner
    for piece in state.black_hand:
        score += VALUES[piece]
    for piece in state.white_hand:
        score -= VALUES[piece]
    return score * player


def board_text(state):
    rows = []
    for row in state.board:
        rows.append(' '.join(
            ('.' if piece is None else ('b' if piece.owner == 1 else 'w') + piece.kind).ljust(3)
            for piece in row
        ))
    return '\n'.join(rows) + f'\nBlack hand: {state.black_hand}; White hand: {state.white_hand}; turn: {state.turn}'
