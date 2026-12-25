"""Shared helpers for the Tic-Tac-Toe search algorithms."""
from collections import deque

EMPTY = " "

def winner(board):
    lines = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]
    for a, b, c in lines:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None

def is_terminal(board):
    return winner(board) is not None or EMPTY not in board

def available_moves(board):
    return [i for i, cell in enumerate(board) if cell == EMPTY]

def play(board, move, mark):
    new_board = list(board)
    new_board[move] = mark
    return tuple(new_board)

def evaluate(board):
    """A simple O-oriented heuristic. Larger values are better for O."""
    w = winner(board)
    if w == "O":
        return 100
    if w == "X":
        return -100

    lines = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]
    score = 0
    for line in lines:
        values = [board[i] for i in line]
        if "X" not in values:
            score += [0, 1, 5, 100][values.count("O")]
        if "O" not in values:
            score -= [0, 1, 5, 100][values.count("X")]
    if board[4] == "O":
        score += 2
    elif board[4] == "X":
        score -= 2
    return score

def children(state):
    """Generate next states. State is (board, whose_turn, first_O_move)."""
    board, turn, first_move = state
    next_turn = "X" if turn == "O" else "O"
    result = []
    for move in available_moves(board):
        next_first = move if turn == "O" and first_move is None else first_move
        result.append(((play(board, move, turn), next_turn, next_first), move))
    return result

def choose_fallback(board):
    """Pick the move with the best immediate heuristic if no O-win is found."""
    moves = available_moves(board)
    if not moves:
        return None
    best_move = moves[0]
    best_score = float("-inf")
    for move in moves:
        score = evaluate(play(board, move, "O"))
        # Prefer a center/corner slightly when scores are tied.
        if move == 4:
            score += 0.5
        elif move in (0, 2, 6, 8):
            score += 0.2
        if score > best_score:
            best_score, best_move = score, move
    return best_move

def first_move_from_path(state):
    return state[2]
