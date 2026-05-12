import tkinter as tk
from tkinter import messagebox
import random

question_sets = [

    # Set 1
    [
        {
            "question": "What is the capital of India?",
            "options": ["Mumbai", "Delhi", "Chennai", "Kolkata"],
            "answer": "Delhi"
        },
        {
            "question": "Who developed Python?",
            "options": ["Guido van Rossum", "James Gosling", "Dennis Ritchie", "Elon Musk"],
            "answer": "Guido van Rossum"
        },
        {
            "question": "Which keyword is used to create a function in Python?",
            "options": ["func", "define", "def", "function"],
            "answer": "def"
        }
    ],

    # Set 2
    [
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["Earth", "Mars", "Venus", "Jupiter"],
            "answer": "Mars"
        },
        {
            "question": "What does HTML stand for?",
            "options": [
                "Hyper Text Markup Language",
                "High Transfer Machine Language",
                "Hyper Tool Multi Language",
                "None"
            ],
            "answer": "Hyper Text Markup Language"
        },
        {
            "question": "Which company developed Java?",
            "options": ["Microsoft", "Sun Microsystems", "Google", "Apple"],
            "answer": "Sun Microsystems"
        }
    ],

    # Set 3
    [
        {
            "question": "Which data type stores True or False?",
            "options": ["int", "float", "bool", "str"],
            "answer": "bool"
        },
        {
            "question": "What is 10 + 5 * 2?",
            "options": ["30", "20", "15", "25"],
            "answer": "20"
        },
        {
            "question": "Which symbol is used for comments in Python?",
            "options": ["//", "#", "/*", "--"],
            "answer": "#"
        }
    ]
]


class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz App")
        self.root.geometry("650x500")
        self.root.config(bg="#2c3e50")

        self.score = 0
        self.q_no = 0

        self.used_sets = []

        self.questions = self.get_new_question_set()

        self.title = tk.Label(
            root,
            text="Quiz App",
            font=("Arial", 24, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        self.title.pack(pady=20)

        self.question_label = tk.Label(
            root,
            text="",
            font=("Arial", 16),
            wraplength=550,
            bg="#2c3e50",
            fg="white"
        )
        self.question_label.pack(pady=20)

        self.selected_option = tk.StringVar()

        self.option_buttons = []

        for i in range(4):
            btn = tk.Radiobutton(
                root,
                text="",
                variable=self.selected_option,
                value="",
                font=("Arial", 14),
                bg="white",
                width=35,
                anchor="w"
            )

            btn.pack(pady=5)

            self.option_buttons.append(btn)

        self.submit_btn = tk.Button(
            root,
            text="Submit",
            font=("Arial", 14, "bold"),
            bg="#27ae60",
            fg="white",
            command=self.check_answer
        )

        self.submit_btn.pack(pady=20)

        self.score_label = tk.Label(
            root,
            text=f"Score: {self.score}",
            font=("Arial", 14),
            bg="#2c3e50",
            fg="white"
        )

        self.score_label.pack()

        self.load_question()

    def get_new_question_set(self):

        if len(self.used_sets) == len(question_sets):
            self.used_sets = []

        available_sets = [
            i for i in range(len(question_sets))
            if i not in self.used_sets
        ]

        selected_index = random.choice(available_sets)

        self.used_sets.append(selected_index)

        return question_sets[selected_index]

    def load_question(self):

        self.selected_option.set("")

        current_q = self.questions[self.q_no]

        self.question_label.config(
            text=f"Q{self.q_no + 1}. {current_q['question']}"
        )

        for i in range(4):
            self.option_buttons[i].config(
                text=current_q["options"][i],
                value=current_q["options"][i]
            )

    def check_answer(self):

        selected = self.selected_option.get()

        if selected == "":
            messagebox.showwarning(
                "Warning",
                "Please select an option!"
            )
            return

        correct_answer = self.questions[self.q_no]["answer"]

        if selected == correct_answer:
            self.score += 1

        self.score_label.config(text=f"Score: {self.score}")

        self.q_no += 1

        if self.q_no < len(self.questions):
            self.load_question()

        else:
            messagebox.showinfo(
                "Quiz Completed",
                f"Your Final Score is {self.score}/{len(self.questions)}"
            )

            play_again = messagebox.askyesno(
                "Play Again",
                "Do you want to play again?"
            )

            if play_again:
                self.restart_quiz()
            else:
                self.root.destroy()

    def restart_quiz(self):

        self.score = 0
        self.q_no = 0

        self.questions = self.get_new_question_set()

        self.score_label.config(text=f"Score: {self.score}")

        self.load_question()


root = tk.Tk()

app = QuizApp(root)

root.mainloop()