from datetime import datetime
from utils import accounts
from deposit_money import deposit_money
from display_balance import display_balance
from statement import statement
from withdraw_money import withdraw_money


def atm():


    print("\n","*"*35)
    print("    🏧 ATM Simulation System 🏧")
    print("*"*35)
    print("-"*35)

    acc_no = input("Enter Your Account No. : ")
    if len(acc_no)!= 10:
        print("⚠️ Invalid Account Number") 
        print("Please Try Again")
        return atm()
    

    if acc_no not in accounts:
        print("⚠️ Account not found.")
        return atm()


    while True:

        print("\n","*"*35)
        print("    🏧 ATM Simulation System 🏧")
        print("*"*35)
        print("-"*35)
        
        print("\n1. Deposit Money")
        print("2. Display Balance")
        print("3. Statement")
        print("4. Withdraw Money")
        print("5. Exit")
        print("\n","-"*35)

        

        choice = int(input("Enter your choice (1-5): "))
        if choice == 1:
            deposit_money(acc_no)
        elif choice == 2 :
            display_balance(acc_no)
        elif choice == 3:
            statement(acc_no)
        elif choice == 4:
            withdraw_money(acc_no)
        elif choice == 5:
            print("\n✅ Thank you for using the ATM System. Goodbye! 👋")
            break
        else:
            print("⚠️  Invalid choice! Please enter a number between 1 and 5.")


atm()


