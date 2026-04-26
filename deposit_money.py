import datetime
from utils import accounts

def deposit_money(acc_no):
    account = accounts[acc_no]
    print("\n","#"*35)
    print(f"Remark : Daily Deposit Limit is Rs. 50000.00")
    print("#"*35)

    amount = input("  Enter amount to deposit (or 0 to cancel): Rs. ").strip()
    if amount == 0:
        print("Transaction cancelled.")
        
    elif not amount.isdigit():
        print("Invalid amount. Please enter numbers only.")
    else : 
        account["total_balance"] += int(amount) 
        account["transactions"].append({"Amt":amount,"Time":datetime.datetime.now()})
        print("Transaction Completed Successfully")





    

    