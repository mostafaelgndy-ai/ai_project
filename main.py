import tkinter as tk
from tkinter import messagebox
from algorithms import bfs, dfs, lds, ucs, greedy
from algorithms.common import EMPTY, winner, is_terminal

ALGORITHMS = {
    "BFS": bfs.get_move,
    "DFS": dfs.get_move,
    "LDS / DLS (limit = 3)": lds.get_move,
    "UCS": ucs.get_move,
    "Greedy": greedy.get_move,
}

class TicTacToeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe Search Algorithms")
        self.root.resizable(False, False)
        self.board = [EMPTY] * 9
        self.game_over = False
        self.algorithm = tk.StringVar(value="BFS")

        tk.Label(root, text="Tic-Tac-Toe AI", font=("Arial", 19, "bold")).pack(pady=(12, 4))
        top = tk.Frame(root)
        top.pack(pady=5)
        tk.Label(top, text="AI Algorithm:").pack(side="left", padx=5)
        self.menu = tk.OptionMenu(top, self.algorithm, *ALGORITHMS.keys())
        self.menu.config(width=18)
        self.menu.pack(side="left")

        self.status = tk.Label(root, text="Your turn (X)", font=("Arial", 12))
        self.status.pack(pady=7)

        grid = tk.Frame(root)
        grid.pack(padx=12, pady=5)
        self.buttons = []
        for i in range(9):
            button = tk.Button(
                grid, text="", font=("Arial", 25, "bold"),
                width=4, height=2, command=lambda idx=i: self.human_move(idx)
            )
            button.grid(row=i // 3, column=i % 3, padx=3, pady=3)
            self.buttons.append(button)

        bottom = tk.Frame(root)
        bottom.pack(pady=12)
        tk.Button(bottom, text="New Game", width=12, command=self.reset).pack(side="left", padx=5)
        tk.Button(bottom, text="Exit", width=12, command=root.destroy).pack(side="left", padx=5)

        tk.Label(root, text="You are X  |  Computer is O", font=("Arial", 9)).pack(pady=(0, 10))

    def human_move(self, index):
        if self.game_over or self.board[index] != EMPTY:
            return
        self.board[index] = "X"
        self.refresh()
        if self.check_end():
            return
        self.status.config(text="Computer is thinking...")
        self.root.after(250, self.ai_move)

    def ai_move(self):
        if self.game_over:
            return
        algorithm = ALGORITHMS[self.algorithm.get()]
        move = algorithm(self.board)
        if move is not None and self.board[move] == EMPTY:
            self.board[move] = "O"
        self.refresh()
        self.check_end()

    def refresh(self):
        for i, value in enumerate(self.board):
            self.buttons[i].config(text="" if value == EMPTY else value,
                                   state="disabled" if value != EMPTY or self.game_over else "normal")
        if not self.game_over:
            self.status.config(text="Your turn (X)")

    def check_end(self):
        result = winner(self.board)
        if result == "X":
            self.game_over = True
            self.status.config(text="You win!")
            messagebox.showinfo("Game Over", "You win!")
        elif result == "O":
            self.game_over = True
            self.status.config(text="Computer wins!")
            messagebox.showinfo("Game Over", "Computer wins!")
        elif is_terminal(self.board):
            self.game_over = True
            self.status.config(text="Draw!")
            messagebox.showinfo("Game Over", "It's a draw!")
        if self.game_over:
            for button in self.buttons:
                button.config(state="disabled")
        return self.game_over

    def reset(self):
        self.board = [EMPTY] * 9
        self.game_over = False
        for button in self.buttons:
            button.config(text="", state="normal")
        self.status.config(text="Your turn (X)")

if __name__ == "__main__":
    window = tk.Tk()
    TicTacToeApp(window)
    window.mainloop()
