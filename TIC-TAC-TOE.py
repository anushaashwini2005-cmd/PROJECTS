import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.geometry("400x450")
        self.root.config(bg="#2c3e50")

        self.current_player = "X"
        self.board = [""] * 9

        self.title_label = tk.Label(
            root,
            text="Tic Tac Toe",
            font=("Arial", 22, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        self.title_label.pack(pady=10)

        self.turn_label = tk.Label(
            root,
            text=f"Player {self.current_player}'s Turn",
            font=("Arial", 14),
            bg="#2c3e50",
            fg="white"
        )
        self.turn_label.pack()

        self.frame = tk.Frame(root, bg="#2c3e50")
        self.frame.pack(pady=20)

        self.buttons = []

        for i in range(9):
            button = tk.Button(
                self.frame,
                text="",
                font=("Arial", 24, "bold"),
                width=5,
                height=2,
                bg="white",
                command=lambda i=i: self.make_move(i)
            )

            button.grid(row=i // 3, column=i % 3, padx=5, pady=5)
            self.buttons.append(button)

        self.reset_button = tk.Button(
            root,
            text="Restart Game",
            font=("Arial", 14, "bold"),
            bg="#27ae60",
            fg="white",
            command=self.reset_game
        )
        self.reset_button.pack(pady=10)

    def make_move(self, index):
        if self.board[index] == "":
            self.board[index] = self.current_player
            self.buttons[index].config(text=self.current_player)

            if self.check_winner():
                messagebox.showinfo(
                    "Game Over",
                    f"Player {self.current_player} Wins!"
                )
                self.reset_game()   # Automatically starts new game

            elif "" not in self.board:
                messagebox.showinfo("Game Over", "It's a Draw!")
                self.reset_game()   # Automatically starts new game

            else:
                self.current_player = "O" if self.current_player == "X" else "X"

                self.turn_label.config(
                    text=f"Player {self.current_player}'s Turn"
                )

    def check_winner(self):
        winning_combinations = [
            [0, 1, 2],
            [3, 4, 5],
            [6, 7, 8],
            [0, 3, 6],
            [1, 4, 7],
            [2, 5, 8],
            [0, 4, 8],
            [2, 4, 6]
        ]

        for combo in winning_combinations:
            a, b, c = combo

            if (
                self.board[a] == self.board[b] == self.board[c]
                and self.board[a] != ""
            ):
                return True

        return False

    def reset_game(self):
        self.current_player = "X"
        self.board = [""] * 9

        self.turn_label.config(text="Player X's Turn")

        for button in self.buttons:
            button.config(text="")


root = tk.Tk()
game = TicTacToe(root)
root.mainloop()