from bank import Bank
from account import BankAccount
import sys

def get_valid_float(prompt: str) -> float:
    """Helper function to get a valid float input from the user."""
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def account_menu(account: BankAccount, bank: Bank):
    """Menu displayed after a user successfully logs in."""
    while True:
        print(f"\n--- Account Menu: {account.name} (Acc: {account.account_number}) ---")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer Money")
        print("5. View Transaction History")
        print("6. Logout")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            print(f"Current Balance: ${account.get_balance():.2f}")
        
        elif choice == '2':
            amount = get_valid_float("Enter amount to deposit: $")
            if account.deposit(amount):
                bank.save_to_csv()
        
        elif choice == '3':
            amount = get_valid_float("Enter amount to withdraw: $")
            if account.withdraw(amount):
                bank.save_to_csv()
        
        elif choice == '4':
            recipient_acc = input("Enter recipient's Account Number: ")
            amount = get_valid_float("Enter amount to transfer: $")
            if bank.transfer(account, recipient_acc, amount):
                bank.save_to_csv()
        
        elif choice == '5':
            account.print_transaction_history()
        
        elif choice == '6':
            print("Logging out...")
            break
        
        else:
            print("Invalid choice. Please try again.")


def main_menu():
    """Main menu displayed when the program starts."""
    bank = Bank("Global Standard Bank")
    print(f"Welcome to {bank.name}!")

    while True:
        print("\n--- Main Menu ---")
        print("1. Create New Account")
        print("2. Login")
        print("3. View All Accounts (Admin)")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            name = input("Enter your full name: ")
            
            # Simple validation to ensure positive initial deposit
            while True:
                initial_deposit = get_valid_float("Enter initial deposit amount: $")
                if initial_deposit >= 0:
                    break
                print("Initial deposit cannot be negative.")
                
            pin = input("Create a 4-digit PIN: ")
            # Basic PIN validation
            while len(pin) != 4 or not pin.isdigit():
                print("PIN must be exactly 4 digits.")
                pin = input("Create a 4-digit PIN: ")

            bank.create_account(name, initial_deposit, pin)
            bank.save_to_csv()

        elif choice == '2':
            username = input("Enter your Username (Full Name): ")
            account_number = input("Enter your Account Number: ")
            pin = input("Enter your PIN: ")
            
            account = bank.authenticate_user(username, account_number, pin)
            if account:
                account_menu(account, bank)

        elif choice == '3':
            admin_pin = input("Enter Admin PIN: ")
            bank.show_accounts_dataframe(admin_pin)
            
        elif choice == '4':
            bank.save_to_csv()
            print("Thank you for using our banking system. Goodbye!")
            sys.exit(0)
            
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\nProgram interrupted. Exiting...")
        sys.exit(0)
