TIC-TAC-TOE USING SEARCH ALGORITHMS
===================================

Requirements:
- Python 3
- Tkinter (usually included with Python on Windows)

Files:
- main.py                 GUI and game control
- algorithms/bfs.py       Breadth-First Search
- algorithms/dfs.py       Depth-First Search
- algorithms/lds.py       Depth-Limited Search (limit = 3)
- algorithms/ucs.py       Uniform-Cost Search
- algorithms/greedy.py    Greedy Best-First Search
- algorithms/common.py    Shared game/search helpers

How to run:
1. Extract the ZIP file.
2. Open the project folder in VS Code.
3. Open the terminal in that folder.
4. Run:
       python main.py

How to play:
- You play as X.
- The computer plays as O.
- Choose the search algorithm from the dropdown.
- Click a square to make your move.
- Press New Game to restart.

Important project note:
These are basic uninformed/informed search demonstrations over the Tic-Tac-Toe
game-state tree. The search goal is to find a terminal state where O wins.
If no O-winning path is found, the algorithm uses a simple heuristic to choose
a fallback move. Therefore, this is an educational comparison of the requested
search algorithms, not a perfect unbeatable Tic-Tac-Toe AI.

LDS note:
Here, LDS is implemented as Depth-Limited Search (DLS), with a default
depth limit of 3 moves/plies. In many AI courses, DLS is the more common
name for this algorithm. If your lecture means Limited Discrepancy Search,
that is a different algorithm and this file should be changed.
