# File: Atm_operations.py
def show_balance(balance):
    print(f"\n--- Your Balance: Rs. {balance} ---")

def show_statement(transactions):
    print("\n--- Transaction Statement ---")
    if not transactions:
        print("No transactions yet.")
    else:
        for transaction in transactions:
            print("->", transaction)
    print("------------------------------")