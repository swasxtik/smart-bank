# 🏦 Smart Bank Management System

A clean, interactive desktop banking application built with Python and Tkinter. The **Smart Bank Management System** allows users to create an account, manage deposits and withdrawals, view real-time balance summaries, and track timestamped transaction histories through an intuitive graphical user interface.

---

## ✨ Features

* **Account Creation:** Register a new customer profile with an initial opening balance and receive an auto-assigned account number (`1001`).
* **Real-Time Balance Dashboard:** Displays the available balance, customer welcome message, account number, and live totals for deposits and withdrawals.
* **Deposit & Withdrawal Management:** Securely add or withdraw funds with input validation, insufficient-balance checks, and confirmation dialogs.
* **Transaction History Log:** Opens a dedicated pop-up window listing all account activities (Account Creation, Deposits, Withdrawals) complete with exact amounts and timestamps.
* **Balance Summary Report:** Generates a quick pop-up overview showing the customer's name, account number, current balance, total deposits, total withdrawals, and total transaction count.
* **Interactive UI:** Features color-coded action buttons with hover effects and dynamic status messages.

---

## 🛠️ Tech Stack

* **Language:** Python 3.x
* **GUI Framework:** `tkinter` (Standard Python Library)
* **Utilities:** `datetime` (Standard Python Library)

*No external third-party packages are required to run this application.*

---

## 🚀 Getting Started

### Prerequisites

Ensure you have **Python 3** installed on your system. You can verify your installation by running:

```bash
python --version
```

*(Note: Tkinter comes pre-installed with most standard Python distributions on Windows and macOS. If you are on Linux and encounter a missing module error, install it via `sudo apt-get install python3-tk`.)*

### Installation & Running the App

1. **Clone or download** this repository to your local machine.
2. **Navigate** to the project directory in your terminal or command prompt:
   ```bash
   cd path/to/your/project
   ```
3. **Run the application:**
   ```bash
   python main.py
   ```

---

## 📖 How to Use

1. **Create an Account:**
   * Enter your full name in the **Customer Name** field.
   * Enter your initial deposit amount in the **Enter Amount (₹)** field.
   * Click **Create Account**.
2. **Deposit Money:**
   * Enter the amount you wish to add in the **Enter Amount (₹)** field.
   * Click **Deposit Money** and confirm the prompt.
3. **Withdraw Money:**
   * Enter the amount you wish to withdraw in the **Enter Amount (₹)** field.
   * Click **Withdraw Money** and confirm the prompt (must not exceed your current balance).
4. **View History & Reports:**
   * Click **Transaction History** to inspect a timestamped log of all past actions.
   * Click **Balance Report** to view a complete statistical summary of your account.
5. **Clear or Exit:**
   * Click **Clear Fields** to reset the text inputs, or **Exit** to close the application.

---

## 📂 Project Structure

```text
├── main.py        # Main application logic and Tkinter GUI layout
└── README.md      # Project documentation
```

---

## 💡 Future Enhancements

* Persistent storage using SQLite or JSON/CSV files so account data is saved between sessions.
* Support for multiple customer accounts and user authentication (PIN/Password).
* Exportable PDF or CSV bank statements.