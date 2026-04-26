import datetime
import random
from utils import accounts
Daily_withdrawn_limit = 20000

def withdraw_money(acc_no):
    account = accounts[acc_no]
    print("\n", "#" * 35)
    print(f"Remark : Daily Withdraw Limit is Rs{Daily_withdrawn_limit}.00")
    print("#" * 35)

    amount = input("  Enter amount to withdraw (or 0 to cancel): Rs. ").strip()

    if amount == "0":
        print("Transaction cancelled.")

    elif not amount.isdigit():
        print("Invalid amount. Please enter numbers only.")

    
    elif int(amount) > account["balance"]:
        print("Insufficient balance.")


    else:
        pin = input("Enter the PIN : ").strip()
        if pin == account["pin"]:

            account["balance"] -= int(amount)
            account["daily_withdrawn"] += int(amount)
            account["transactions"].append({
                
                
                "DT amount":        amount,
                "balance_after": account["balance"],
                "date":          datetime.datetime.now()
            })
            print("Transaction Completed Successfully")