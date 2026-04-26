# File: main.py
from Atm_operations import show_balance, show_statement
from Withdraw import withdraw_money
from deposit import deposit_money

balance = 1000
transactions = []

def atm():
    global balance
    global transactions

    while True:
        print("\n==== ATM SYSTEM MENU ====")
        print("1. Display Balance")
        print("2. Withdraw Money")
        print("3. Deposit Money")
        print("4. Statement")
        print("5. Exit")
        
        choice = input("Select option (1-5): ")
        
        if choice == '1':
            show_balance(balance)
            
        elif choice == '2':
            balance, transactions = withdraw_money(balance, transactions)
            
        elif choice == '3':
            balance, transactions = deposit_money(balance, transactions)
            
        elif choice == '4':
            show_statement(transactions)
            
        elif choice == '5':
            print("Thank you for using the ATM.")
            break
        else:
            print("Invalid choice, try again.")

atm()

