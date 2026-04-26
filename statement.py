from utils import accounts

def statement(acc_no):
    account = accounts[acc_no]

    print("=" * 50)
    print("\n  ── STATEMENT ──\n")
    print(f"  Account Holder : {account['name']}")
    print(f"  Account No.    : {acc_no}")
    print()

    txns = account["transactions"]

    if not txns:
        print("  No transactions found.")
        print("  Please use your account to see Transaction history.")
    else:
        print(f"   {'AMOUNT':>12}       DATE")
        print("-" * 35)

        for t in txns:
            print(f"  {t['Amt']:>12}       {t['Time']}")
            print()

    print(f"  Current Balance : {account['balance']}")
    print("=" * 50)