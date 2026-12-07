from tkinter import *
from tkinter import messagebox
from datetime import datetime

root = Tk()
root.title("Smart Bank Management System")
root.geometry("500x720")
root.config(bg="#EAF2F8")
root.resizable(True, True)

balance = 0
transactions = []
created = False
customer = ""
account_no = 1001
total_deposit = 0
total_withdraw = 0

# Update Dashboard
def update_balance():
    balance_label.config(text=f"₹ {balance:.2f}")
    account_label.config(text=f"Account No: {account_no}")
    customer_label.config(text=f"Welcome, {customer}!")

    deposit_label.config(text=f"₹ {total_deposit:.2f}")
    withdraw_label.config(text=f"₹ {total_withdraw:.2f}")

# Save Transaction
def save_transaction(action, amount):
    time = datetime.now().strftime("%d-%m-%Y %I:%M %p")
    transactions.append(
        f"{action} | Rs. {amount:.2f} | {time}"
    )

# Clear Fields
def clear():
    name_entry.delete(0, END)
    amount_entry.delete(0, END)

# Create Account
def create():
    global balance, created, customer

    name = name_entry.get().strip()
    amount = amount_entry.get()

    if name == "" or amount == "":
        messagebox.showerror("Error", "Fill all details")

    elif created:
        messagebox.showerror("Error", "Account already exists")

    else:
        try:
            amount = float(amount)

            if amount < 0:
                messagebox.showerror("Error", "Invalid amount")

            else:
                customer = name
                balance = amount
                created = True

                save_transaction("Account Created", amount)
                update_balance()
                clear()

                status_label.config(
                    text="Account created successfully!",
                    fg="#239B56"
                )

                messagebox.showinfo(
                    "Success",
                    f"Welcome {customer}!\nAccount No: {account_no}"
                )

        except ValueError:
            messagebox.showerror("Error", "Enter valid amount")

# Deposit Money
def deposit():
    global balance, total_deposit

    try:
        amount = float(amount_entry.get())

        if not created:
            messagebox.showerror("Error", "Create account first")

        elif amount <= 0:
            messagebox.showerror("Error", "Enter valid amount")

        elif messagebox.askyesno(
            "Confirm Deposit",
            f"Deposit Rs. {amount:.2f}?"
        ):
            balance += amount
            total_deposit += amount

            save_transaction("Deposit", amount)
            update_balance()
            clear()

            status_label.config(
                text="Money deposited successfully!",
                fg="#239B56"
            )

    except ValueError:
        messagebox.showerror("Error", "Enter valid amount")

# Withdraw Money
def withdraw():
    global balance, total_withdraw

    try:
        amount = float(amount_entry.get())

        if not created:
            messagebox.showerror("Error", "Create account first")

        elif amount <= 0:
            messagebox.showerror("Error", "Enter valid amount")

        elif amount > balance:
            messagebox.showerror("Error", "Insufficient Balance")

        elif messagebox.askyesno(
            "Confirm Withdrawal",
            f"Withdraw Rs. {amount:.2f}?"
        ):
            balance -= amount
            total_withdraw += amount

            save_transaction("Withdrawal", amount)
            update_balance()
            clear()

            status_label.config(
                text="Withdrawal successful!",
                fg="#239B56"
            )

    except ValueError:
        messagebox.showerror("Error", "Enter valid amount")

# Transaction History
def history():
    if not created:
        messagebox.showerror("Error", "Create account first")

    else:
        win = Toplevel(root)
        win.title("Transaction History")
        win.geometry("430x350")
        win.config(bg="#EAF2F8")

        Label(
            win,
            text="TRANSACTION HISTORY",
            font=("Arial", 16, "bold"),
            bg="#EAF2F8",
            fg="#154360"
        ).pack(pady=15)

        box = Listbox(
            win,
            width=48,
            height=12,
            font=("Arial", 10),
            bg="white",
            fg="#154360"
        )
        box.pack(padx=10, pady=10)

        for item in transactions:
            box.insert(END, item)

# Balance Report
def report():
    if created:
        messagebox.showinfo(
            "Balance Report",
            f"Customer: {customer}\n"
            f"Account No: {account_no}\n"
            f"Current Balance: Rs. {balance:.2f}\n"
            f"Total Deposits: Rs. {total_deposit:.2f}\n"
            f"Total Withdrawals: Rs. {total_withdraw:.2f}\n"
            f"Total Transactions: {len(transactions)}"
        )

    else:
        messagebox.showerror("Error", "Create account first")

# Hover Effect
def hover(button, color1, color2):
    button.bind("<Enter>", lambda e: button.config(bg=color2))
    button.bind("<Leave>", lambda e: button.config(bg=color1))

# Heading
Label(
    root,
    text="SMART BANK",
    font=("Arial", 24, "bold"),
    bg="#EAF2F8",
    fg="#154360"
).pack(pady=(15, 2))

Label(
    root,
    text="BANK MANAGEMENT SYSTEM",
    font=("Arial", 11),
    bg="#EAF2F8",
    fg="#566573"
).pack()

# Balance Card
card = Frame(root, bg="#154360", padx=20, pady=12)
card.pack(pady=12, fill="x", padx=35)

Label(
    card,
    text="AVAILABLE BALANCE",
    font=("Arial", 11, "bold"),
    bg="#154360",
    fg="white"
).pack()

balance_label = Label(
    card,
    text="₹ 0.00",
    font=("Arial", 25, "bold"),
    bg="#154360",
    fg="#58D68D"
)
balance_label.pack(pady=5)

# Customer Details
customer_label = Label(
    root,
    text="Welcome, New Customer!",
    font=("Arial", 11, "bold"),
    bg="#EAF2F8",
    fg="#154360"
)
customer_label.pack()

account_label = Label(
    root,
    text="Account No: Not Created",
    font=("Arial", 10),
    bg="#EAF2F8",
    fg="#566573"
)
account_label.pack(pady=3)

# Deposit and Withdrawal Summary
summary = Frame(root, bg="#EAF2F8")
summary.pack(pady=8)

Label(summary, text="Total Deposits",
      bg="#EAF2F8", fg="#239B56",
      font=("Arial", 10, "bold")).grid(row=0, column=0, padx=20)

Label(summary, text="Total Withdrawals",
      bg="#EAF2F8", fg="#CB4335",
      font=("Arial", 10, "bold")).grid(row=0, column=1, padx=20)

deposit_label = Label(summary, text="₹ 0.00",
                      bg="#EAF2F8", fg="#239B56",
                      font=("Arial", 11, "bold"))
deposit_label.grid(row=1, column=0)

withdraw_label = Label(summary, text="₹ 0.00",
                       bg="#EAF2F8", fg="#CB4335",
                       font=("Arial", 11, "bold"))
withdraw_label.grid(row=1, column=1)

# Input Section
Label(
    root,
    text="Customer Name",
    font=("Arial", 11, "bold"),
    bg="#EAF2F8",
    fg="#154360"
).pack()

name_entry = Entry(root, font=("Arial", 12),
                   width=30, bd=2, relief="groove")
name_entry.pack(pady=5)

Label(
    root,
    text="Enter Amount (₹)",
    font=("Arial", 11, "bold"),
    bg="#EAF2F8",
    fg="#154360"
).pack()

amount_entry = Entry(root, font=("Arial", 12),
                     width=30, bd=2, relief="groove")
amount_entry.pack(pady=5)

# Buttons
buttons = [
    ("Create Account", create, "#2874A6"),
    ("Deposit Money", deposit, "#239B56"),
    ("Withdraw Money", withdraw, "#CB4335"),
    ("Transaction History", history, "#7D3C98"),
    ("Balance Report", report, "#D68910"),
    ("Clear Fields", clear, "#566573"),
    ("Exit", root.destroy, "#34495E")
]

for text, command, color in buttons:
    btn = Button(
        root,
        text=text,
        command=command,
        bg=color,
        fg="white",
        font=("Arial", 10, "bold"),
        width=25,
        height=1,
        relief="flat",
        cursor="hand2"
    )
    btn.pack(pady=3)
    hover(btn, color, "#1B2631")

# Status Message
status_label = Label(
    root,
    text="Welcome to Smart Bank",
    font=("Arial", 10, "bold"),
    bg="#EAF2F8",
    fg="#566573"
)
status_label.pack(pady=8)

root.mainloop()