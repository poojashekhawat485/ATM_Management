# File: deposit.py
def deposit_money(balance, transactions):
    print("\n--- Deposit Section ---")
    amount_str = input("Enter deposit amount (Rs.): ")
    amount = int(amount_str)
    
    if amount > 0:
        balance = balance + amount
        transactions.append("Deposit: +Rs." + str(amount))
        print("Done: Rs.", amount, "deposited successfully.")
    else:
        print("Error: Invalid Amount.")
        
    return balance, transactions