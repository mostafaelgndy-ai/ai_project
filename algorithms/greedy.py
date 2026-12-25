"""Greedy Best-First Search: expands the state with the best O heuristic."""
import heapq
import itertools
from .common import children, is_terminal, winner, evaluate, choose_fallback

def get_move(board):
    start = (tuple(board), "O", None)
    counter = itertools.count()
    frontier = [(-evaluate(start[0]), next(counter), start)]
    visited = set()
    while frontier:
        _, _, state = heapq.heappop(frontier)
        current, turn, first_move = state
        key = (current, turn)
        if key in visited:
            continue
        visited.add(key)
        if is_terminal(current):
            if winner(current) == "O" and first_move is not None:
                return first_move
            continue
        for child, _ in children(state):
            heapq.heappush(frontier, (-evaluate(child[0]), next(counter), child))
    return choose_fallback(board)
