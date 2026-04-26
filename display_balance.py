from utils import accounts

def display_balance(acc_no):
    account = accounts[acc_no]

    print("\n","="*35)
    print("\n  <── ACCOUNT BALANCE ──>")
    print(f"  Account Holder : {account['name']}")
    print(f"  Account No.    : {acc_no}")
    print()
    print("  ─────────────────────────────────")
    print(f"    Available Balance              │")
    print(f"    Rs.{(account['balance']):<31}  ")
    print("  ─────────────────────────────────")
    print(f"    Total Balance (incl. pending)  ")
    print(f"   Rs.{(account['total_balance']):<31}  │")
    print("  <─────────────────────────────────> ")
    print("\n","="*35)
   