"""Depth-Limited Search (DLS), with a default depth limit of 3 plies."""
from .common import children, is_terminal, winner, choose_fallback

DEPTH_LIMIT = 3

def get_move(board, depth_limit=DEPTH_LIMIT):
    start = (tuple(board), "O", None)
    stack = [(start, 0)]
    best_state = None
    while stack:
        state, depth = stack.pop()
        current, turn, first_move = state
        if is_terminal(current):
            if winner(current) == "O" and first_move is not None:
                return first_move
            continue
        if depth >= depth_limit:
            continue
        for child, _ in reversed(children(state)):
            stack.append((child, depth + 1))
    return choose_fallback(board)
