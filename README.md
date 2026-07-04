# 🏦 Python Banking System CLI

A command-line banking system built in Python to practice and demonstrate **Object-Oriented Programming (OOP)** concepts including **Encapsulation**, **Composition**, and **Data Persistence** with `pandas`.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🆕 Create Account | Register with your name, initial deposit, and a secure 4-digit PIN |
| 🔐 Secure Login | Authenticate with Username + Account Number + PIN |
| 💰 Deposit | Add funds to your account |
| 💸 Withdraw | Withdraw funds with balance validation |
| 🔁 Transfer | Send money to another account by account number |
| 📜 Transaction History | View a timestamped log of all transactions |
| 🛡️ Admin Panel | View all accounts in a pandas DataFrame (PIN-protected) |
| 💾 Data Persistence | All data is automatically saved to and loaded from a CSV file |

---

## 🧠 OOP Concepts Demonstrated

### Encapsulation
Private attributes (`__balance`, `__pin`, `__transactions`) on `BankAccount` prevent direct external access. Sensitive data can only be interacted with through controlled public methods.

### Composition
The `Bank` class *has-a* collection of `BankAccount` objects. It manages the accounts dictionary and delegates account-specific operations to the `BankAccount` class.

### Data Hiding
`to_dict()`, `_add_transaction()`, `_withdraw_for_transfer()`, and `_deposit_from_transfer()` use Python's protected/private naming conventions to separate internal logic from the public interface.

---

## 📁 Project Structure

```
Banking-System-Cli/
│
├── account.py       # Transaction & BankAccount classes
├── bank.py          # Bank class (manages accounts + CSV I/O)
├── main.py          # CLI entry point & menus
├── bank_data.csv    # Auto-generated data file (git-ignored)
└── .gitignore
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pandas

### Install Dependencies

```bash
pip install pandas
```

### Run the Application

```bash
python main.py
```

---

## 🗺️ Usage Guide

### Main Menu
```
--- Main Menu ---
1. Create New Account
2. Login
3. View All Accounts (Admin)
4. Exit
```

### Creating an Account
Enter your full name, an initial deposit, and a **4-digit PIN**. You will be given a unique **6-digit Account Number** — save it for login!

### Logging In
```
Enter your Username (Full Name): Abdul Samad
Enter your Account Number: 123456
Enter your PIN: ****
```
All three fields must match for access to be granted.

### Account Menu (after login)
```
--- Account Menu ---
1. Check Balance
2. Deposit
3. Withdraw
4. Transfer Money
5. View Transaction History
6. Logout
```

### Transferring Money
Select **4. Transfer Money**, enter the recipient's account number and the amount. The transfer will show up in both accounts' transaction histories.

### Admin Panel
From the main menu, select **3. View All Accounts (Admin)** and enter the admin PIN:
```
Enter Admin PIN: 4444
```
This displays a full pandas DataFrame of all registered accounts.

---

## 🔒 Security Notes

- PINs are stored as plain text in `bank_data.csv` — this is intentional for learning purposes. In a real application, passwords should be **hashed** (e.g., using `bcrypt`).
- `bank_data.csv` is included in `.gitignore` to prevent sensitive data from being uploaded to GitHub.
- The admin PIN (`4444`) is hardcoded in `bank.py` as a class variable for demonstration purposes.

---

## 📦 Data Persistence

Account data is automatically saved to `bank_data.csv` after every:
- Account creation
- Deposit
- Withdrawal
- Transfer

When the program restarts, it automatically loads all existing accounts from the CSV file, so your data persists between sessions.

---

## 🛠️ Built With

- **Python 3** — Core language
- **pandas** — CSV read/write and DataFrame display
- **datetime** — Transaction timestamping
- **random** — Unique account number generation

---

## 👤 Author

**Abdul Samad** — [@abdulsamadchishti07](https://github.com/abdulsamadchishti07)
