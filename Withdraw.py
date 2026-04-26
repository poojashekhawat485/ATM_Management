# File: Withdraw.py
def withdraw_money(balance, transactions):
    print("\n--- Withdraw Section ---")
    amount_str = input("Enter withdrawal amount (Rs.): ")
    amount = int(amount_str)
    
    if amount > 0 and amount <= balance:
        balance = balance - amount
        transactions.append("Withdraw: -Rs." + str(amount))
        print("Done: Rs.", amount, "withdrawn successfully.")
    elif amount > balance:
        print("Error: Insufficient balance.")
    else:
        print("Error: Invalid amount.")
        
    return balance, transactions