import tkinter as tk
from tkinter import messagebox, ttk
import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"


class ExpenseTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Expense Tracker")
        self.root.geometry("700x580")
        self.root.config(bg="#2c3e50")

        # ===== Title =====
        title = tk.Label(
            root,
            text="Expense Tracker",
            font=("Arial", 22, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        title.pack(pady=10)

        # ===== Input Frame =====
        input_frame = tk.Frame(
            root,
            bg="#34495e",
            padx=10,
            pady=10
        )
        input_frame.pack(
            pady=10,
            fill="x",
            padx=15
        )

        # ===== Expense Name =====
        tk.Label(
            input_frame,
            text="Expense Name",
            bg="#34495e",
            fg="white"
        ).grid(row=0, column=0, padx=5, pady=5)

        self.name_entry = tk.Entry(
            input_frame,
            width=25
        )
        self.name_entry.grid(
            row=0,
            column=1,
            padx=5
        )

        # ===== Amount =====
        tk.Label(
            input_frame,
            text="Amount",
            bg="#34495e",
            fg="white"
        ).grid(row=1, column=0, padx=5, pady=5)

        self.amount_entry = tk.Entry(
            input_frame,
            width=25
        )
        self.amount_entry.grid(
            row=1,
            column=1,
            padx=5
        )

        # ===== Category =====
        tk.Label(
            input_frame,
            text="Category",
            bg="#34495e",
            fg="white"
        ).grid(row=2, column=0, padx=5, pady=5)

        self.category_box = ttk.Combobox(
            input_frame,
            values=[
                "Food",
                "Travel",
                "Shopping",
                "Bills",
                "Other"
            ],
            state="readonly",
            width=22
        )

        self.category_box.grid(
            row=2,
            column=1,
            padx=5
        )

        self.category_box.current(0)

        # ===== Buttons =====
        add_btn = tk.Button(
            input_frame,
            text="Add Expense",
            bg="#27ae60",
            fg="white",
            width=15,
            command=self.add_expense
        )

        add_btn.grid(
            row=3,
            column=0,
            pady=10
        )

        delete_btn = tk.Button(
            input_frame,
            text="Delete Selected",
            bg="#c0392b",
            fg="white",
            width=15,
            command=self.delete_expense
        )

        delete_btn.grid(
            row=3,
            column=1,
            pady=10
        )

        total_btn = tk.Button(
            input_frame,
            text="Calculate Total",
            bg="#2980b9",
            fg="white",
            width=15,
            command=self.calculate_total
        )

        total_btn.grid(
            row=4,
            column=0,
            pady=5
        )

        clear_btn = tk.Button(
            input_frame,
            text="Clear Fields",
            bg="#8e44ad",
            fg="white",
            width=15,
            command=self.clear_fields
        )

        clear_btn.grid(
            row=4,
            column=1,
            pady=5
        )

        clear_all_btn = tk.Button(
            input_frame,
            text="Clear All",
            bg="#e67e22",
            fg="white",
            width=15,
            command=self.clear_all_expenses
        )

        clear_all_btn.grid(
            row=5,
            column=0,
            pady=5
        )

        # ===== Treeview =====
        self.tree = ttk.Treeview(
            root,
            columns=(
                "Date",
                "Name",
                "Amount",
                "Category"
            ),
            show="headings",
            height=12
        )

        self.tree.heading("Date", text="Date")
        self.tree.heading("Name", text="Expense")
        self.tree.heading("Amount", text="Amount")
        self.tree.heading("Category", text="Category")

        self.tree.column("Date", width=120)
        self.tree.column("Name", width=180)
        self.tree.column("Amount", width=100)
        self.tree.column("Category", width=120)

        self.tree.pack(
            padx=15,
            pady=10
        )

        # ===== Total Label =====
        self.total_label = tk.Label(
            root,
            text="Total Spent: ₹0",
            font=("Arial", 16, "bold"),
            bg="#2c3e50",
            fg="white"
        )

        self.total_label.pack(pady=10)

        self.create_file()
        self.load_expenses()

    # ===== Create CSV File =====
    def create_file(self):

        if not os.path.exists(FILE_NAME):

            with open(FILE_NAME, "w", newline="") as file:

                writer = csv.writer(file)

                writer.writerow([
                    "Date",
                    "Name",
                    "Amount",
                    "Category"
                ])

    # ===== Add Expense =====
    def add_expense(self):

        name = self.name_entry.get()
        amount = self.amount_entry.get()
        category = self.category_box.get()

        if name == "" or amount == "":

            messagebox.showerror(
                "Error",
                "All fields are required!"
            )

            return

        try:
            amount = float(amount)

            if amount <= 0:

                messagebox.showerror(
                    "Error",
                    "Amount must be greater than 0!"
                )

                return

        except ValueError:

            messagebox.showerror(
                "Error",
                "Amount must be a number!"
            )

            return

        date = datetime.now().strftime("%d-%m-%Y")

        with open(FILE_NAME, "a", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                date,
                name,
                amount,
                category
            ])

        self.tree.insert(
            "",
            "end",
            values=(
                date,
                name,
                amount,
                category
            )
        )

        self.update_total()

        self.name_entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)

        messagebox.showinfo(
            "Success",
            "Expense added successfully!"
        )

    # ===== Load Expenses =====
    def load_expenses(self):

        total = 0

        with open(FILE_NAME, "r") as file:

            reader = csv.reader(file)

            next(reader)

            for row in reader:

                self.tree.insert(
                    "",
                    "end",
                    values=row
                )

                total += float(row[2])

        self.total_label.config(
            text=f"Total Spent: ₹{total}"
        )

    # ===== Update Total =====
    def update_total(self):

        total = 0

        for item in self.tree.get_children():

            values = self.tree.item(item)["values"]

            total += float(values[2])

        self.total_label.config(
            text=f"Total Spent: ₹{total}"
        )

    # ===== Calculate Total =====
    def calculate_total(self):

        total = 0

        for item in self.tree.get_children():

            values = self.tree.item(item)["values"]

            total += float(values[2])

        messagebox.showinfo(
            "Total Expense",
            f"Total Expense: ₹{total}"
        )

    # ===== Delete Selected Expense =====
    def delete_expense(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showwarning(
                "Warning",
                "Select an expense to delete!"
            )

            return

        confirm = messagebox.askyesno(
            "Confirm",
            "Do you want to delete selected expense?"
        )

        if confirm:

            for item in selected:

                self.tree.delete(item)

            self.save_all_data()
            self.update_total()

            messagebox.showinfo(
                "Deleted",
                "Expense deleted successfully!"
            )

    # ===== Clear Input Fields =====
    def clear_fields(self):

        self.name_entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)

        self.category_box.current(0)

        messagebox.showinfo(
            "Cleared",
            "Input fields cleared!"
        )

    # ===== Clear All Expenses =====
    def clear_all_expenses(self):

        confirm = messagebox.askyesno(
            "Confirm",
            "Do you want to delete all expenses?"
        )

        if confirm:

            for item in self.tree.get_children():

                self.tree.delete(item)

            self.save_all_data()
            self.update_total()

            messagebox.showinfo(
                "Cleared",
                "All expenses cleared successfully!"
            )

    # ===== Save Updated Data =====
    def save_all_data(self):

        with open(FILE_NAME, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Date",
                "Name",
                "Amount",
                "Category"
            ])

            for item in self.tree.get_children():

                writer.writerow(
                    self.tree.item(item)["values"]
                )


# ===== Main Window =====
root = tk.Tk()

app = ExpenseTracker(root)

root.mainloop()