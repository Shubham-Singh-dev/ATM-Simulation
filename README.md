# 🏧 ATM Simulation System

A console-based ATM simulation built in **Python** that replicates core banking operations like deposits, withdrawals, balance display, and transaction history.

---

## 📁 Project Structure

```
ATM_Simulation/
│
├── main.py              # Entry point — login & menu loop
├── utils.py             # Shared account data
├── deposit_money.py     # Deposit functionality
├── withdraw_money.py    # Withdraw functionality
├── display_balance.py   # Balance display
└── statement.py         # Transaction history
```

---

## ✨ Features

- 🔐 **Account Login** — Enter account number once per session
- 🔑 **PIN Verification** — Required before withdrawal
- 💰 **Deposit Money** — With daily limit of Rs. 50,000
- 💸 **Withdraw Money** — With daily limit of Rs. 20,000
- 📊 **Display Balance** — Shows available & total balance
- 🧾 **Mini Statement** — Full transaction history with date & time
- ✅ **Input Validation** — Handles invalid inputs gracefully
- 🔄 **Session Reset** — Restarts for next user after exit

---

## 🚀 How to Run

**1. Clone the repository**
```bash
git clone https://github.com/Shubham-Singh-dev/ATM-Simulation.git
cd ATM-Simulation
```

**2. Run the program**
```bash
python main.py
```

> No external libraries required — uses Python standard library only.

---

## 🧪 Test Accounts

| Account No.  | PIN  | Name          | Balance      |
|--------------|------|---------------|--------------|
| 2378902341   | 1111 | Arjun Singh   | Rs. 15,000   |
| 7890124532   | 2222 | Priya Sharma  | Rs. 8,200    |

---

## 📸 Sample Output

```
 ***********************************
     🏧 ATM Simulation System 🏧
 ***********************************
 -----------------------------------

1. Deposit Money
2. Display Balance
3. Statement
4. Withdraw Money
5. Exit

 -----------------------------------
Enter Your Account No. : 2378902341
Enter your choice (1-5): 2

 ===================================

  <── ACCOUNT BALANCE ──>
  Account Holder : Arjun Singh
  Account No.    : 2378902341

  ─────────────────────────────────
    Available Balance
    Rs.15000.0
  ─────────────────────────────────
    Total Balance (incl. pending)
    Rs.15500.0
  <─────────────────────────────────>
```

---

## 🛠️ Built With

- **Language** — Python 3
- **Concepts Used** — Functions, Dictionaries, Modules, Input Validation, File Separation

---

## 👨‍💻 Author

**Shubham Kumar Singh**  
[GitHub](https://github.com/Shubham-Singh-dev)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
