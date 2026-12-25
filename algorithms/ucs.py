"""Uniform-Cost Search: every move has cost 1."""
import heapq
import itertools
from .common import children, is_terminal, winner, choose_fallback

def get_move(board):
    start = (tuple(board), "O", None)
    counter = itertools.count()
    frontier = [(0, next(counter), start)]
    best_cost = {(start[0], start[1]): 0}
    while frontier:
        cost, _, state = heapq.heappop(frontier)
        current, turn, first_move = state
        if is_terminal(current):
            if winner(current) == "O" and first_move is not None:
                return first_move
            continue
        for child, _ in children(state):
            key = (child[0], child[1])
            new_cost = cost + 1
            if new_cost < best_cost.get(key, float("inf")):
                best_cost[key] = new_cost
                heapq.heappush(frontier, (new_cost, next(counter), child))
    return choose_fallback(board)
