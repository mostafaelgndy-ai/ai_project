"""Breadth-First Search: explores states level by level."""
from collections import deque
from .common import children, is_terminal, winner, choose_fallback

def get_move(board):
    start = (tuple(board), "O", None)
    queue = deque([start])
    visited = {start[0:2]}
    while queue:
        state = queue.popleft()
        current, turn, first_move = state
        if is_terminal(current):
            if winner(current) == "O" and first_move is not None:
                return first_move
            continue
        for child, _ in children(state):
            key = child[0:2]
            if key not in visited:
                visited.add(key)
                if is_terminal(child[0]) and winner(child[0]) == "O":
                    return child[2]
                queue.append(child)
    return choose_fallback(board)
