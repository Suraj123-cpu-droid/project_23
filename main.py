import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe")
        self.current_player = "X"
        self.board = [None] * 9  # 3x3 board flattened
        self.buttons = []
        self.score = {"X": 0, "O": 0, "Draws": 0}

        self.create_ui()
        self.update_status()

    def create_ui(self):
        top_frame = tk.Frame(self.root, pady=10)
        top_frame.pack()

        self.status_label = tk.Label(top_frame, text="", font=("Helvetica", 14))
        self.status_label.pack()

        board_frame = tk.Frame(self.root)
        board_frame.pack()

        # Create 3x3 grid of buttons
        for i in range(9):
            b = tk.Button(
                board_frame,
                text="",
                font=("Helvetica", 32),
                width=4,
                height=2,
                command=lambda i=i: self.on_click(i)
            )
            b.grid(row=i//3, column=i%3, padx=5, pady=5)
            self.buttons.append(b)

        bottom_frame = tk.Frame(self.root, pady=10)
        bottom_frame.pack()

        self.score_label = tk.Label(bottom_frame, text=self.score_text(), font=("Helvetica", 12))
        self.score_label.pack(side=tk.LEFT, padx=10)

        restart_btn = tk.Button(bottom_frame, text="Restart Round", command=self.restart_round)
        restart_btn.pack(side=tk.LEFT, padx=5)

        reset_score_btn = tk.Button(bottom_frame, text="Reset Score", command=self.reset_score)
        reset_score_btn.pack(side=tk.LEFT, padx=5)

    def score_text(self):
        return f"X: {self.score['X']}   O: {self.score['O']}   Draws: {self.score['Draws']}"

    def update_status(self, text=None):
        if text:
            self.status_label.config(text=text)
        else:
            self.status_label.config(text=f"Turn: {self.current_player}")

        self.score_label.config(text=self.score_text())

    def on_click(self, index):
        if self.board[index] is not None:
            return  # already filled

        # mark board
        self.board[index] = self.current_player
        self.buttons[index].config(text=self.current_player, state=tk.DISABLED)

        winner = self.check_winner()
        if winner:
            self.handle_win(winner)
            return

        if all(cell is not None for cell in self.board):
            # draw
            self.handle_draw()
            return

        # switch player
        self.current_player = "O" if self.current_player == "X" else "X"
        self.update_status()

    def highlight_cells(self, cells, color="#90ee90"):
        for i in cells:
            self.buttons[i].config(bg=color)

    def clear_highlights(self):
        for b in self.buttons:
            b.config(bg=self.root.cget("bg"))

    def handle_win(self, winner):
        self.score[winner] += 1
        win_cells = self.check_winner(return_cells=True)
        if win_cells:
            self.highlight_cells(win_cells)
        self.update_status(f"Player {winner} wins!")
        # disable remaining buttons
        for b in self.buttons:
            b.config(state=tk.DISABLED)
        # small popup
        messagebox.showinfo("Game Over", f"Player {winner} wins!")
        # allow user to restart with button

    def handle_draw(self):
        self.score["Draws"] += 1
        self.update_status("It's a draw!")
        messagebox.showinfo("Game Over", "It's a draw!")
        # disable all
        for b in self.buttons:
            b.config(state=tk.DISABLED)

    def restart_round(self):
        self.board = [None] * 9
        self.current_player = "X"
        for b in self.buttons:
            b.config(text="", state=tk.NORMAL)
        self.clear_highlights()
        self.update_status()

    def reset_score(self):
        if messagebox.askyesno("Reset Score", "Are you sure you want to reset the score?"):
            self.score = {"X": 0, "O": 0, "Draws": 0}
            self.restart_round()
            self.update_status()

    def check_winner(self, return_cells=False):
        # Winning combos (indices)
        wins = [
            (0,1,2), (3,4,5), (6,7,8),  # rows
            (0,3,6), (1,4,7), (2,5,8),  # cols
            (0,4,8), (2,4,6)            # diagonals
        ]
        for a, b, c in wins:
            if self.board[a] is not None and self.board[a] == self.board[b] == self.board[c]:
                if return_cells:
                    return (a, b, c)
                return self.board[a]
        return None

if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToe(root)
    root.resizable(False, False)
    root.mainloop()
