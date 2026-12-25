"""Depth-First Search: explores one branch as deeply as possible."""
from .common import children, is_terminal, winner, choose_fallback

def get_move(board):
    start = (tuple(board), "O", None)
    stack = [start]
    visited = set()
    while stack:
        state = stack.pop()
        current, turn, first_move = state
        key = (current, turn)
        if key in visited:
            continue
        visited.add(key)
        if is_terminal(current):
            if winner(current) == "O" and first_move is not None:
                return first_move
            continue
        next_states = children(state)
        # Reverse so low-index cells are explored first.
        for child, _ in reversed(next_states):
            stack.append(child)
    return choose_fallback(board)
