import random
import os
import pandas as pd
from account import BankAccount

class Bank:
    """Manages a collection of BankAccount objects (Composition)."""
    
    def __init__(self, name: str, data_file: str = "bank_data.csv"):
        self.name = name
        self.accounts = {}  # Dictionary mapping account_number -> BankAccount object
        self.data_file = data_file
        self.load_from_csv()

    def save_to_csv(self):
        """Saves all accounts to a CSV file using pandas."""
        data = [acc.to_dict() for acc in self.accounts.values()]
        df = pd.DataFrame(data)
        if not df.empty:
            df.to_csv(self.data_file, index=False)
        else:
            pd.DataFrame(columns=["Account Number", "Name", "Balance", "PIN"]).to_csv(self.data_file, index=False)
            
    def load_from_csv(self):
        """Loads accounts from a CSV file using pandas."""
        if os.path.exists(self.data_file):
            try:
                df = pd.read_csv(self.data_file, dtype={"Account Number": str, "PIN": str})
                for _, row in df.iterrows():
                    account = BankAccount(row["Account Number"], row["Name"], float(row["Balance"]), str(row["PIN"]))
                    self.accounts[row["Account Number"]] = account
            except Exception as e:
                print(f"Error loading data from CSV: {e}")

    ADMIN_PIN = "4444"

    def show_accounts_dataframe(self, entered_pin: str):
        """Shows the accounts as a pandas DataFrame. Requires admin PIN."""
        if entered_pin != self.ADMIN_PIN:
            print("\nAccess denied. Incorrect admin PIN.")
            return
        if os.path.exists(self.data_file):
            try:
                df = pd.read_csv(self.data_file, dtype={"Account Number": str, "PIN": str})
                print("\n--- All Bank Accounts (Admin View) ---")
                print(df)
                print("--------------------------------------")
            except Exception as e:
                print(f"Error displaying data: {e}")
        else:
            print("\nNo data available to show.")

    def generate_account_number(self) -> str:
        """Generates a unique 6-digit account number."""
        while True:
            # Generate a 6 digit string
            account_num = str(random.randint(100000, 999999))
            if account_num not in self.accounts:
                return account_num

    def create_account(self, name: str, initial_deposit: float, pin: str) -> BankAccount:
        """Creates a new bank account and adds it to the bank."""
        account_number = self.generate_account_number()
        new_account = BankAccount(account_number, name, initial_deposit, pin)
        self.accounts[account_number] = new_account
        
        print(f"\nAccount created successfully!")
        print(f"Account Name: {name}")
        print(f"Account Number: {account_number}")
        print(f"Please remember your account number and PIN for login.")
        return new_account

    def authenticate_user(self, username: str, account_number: str, pin: str) -> BankAccount:
        """Authenticates a user by username, account number, and PIN."""
        account = self.accounts.get(account_number)
        
        if account and account.name.lower() == username.lower() and account.verify_pin(pin):
            print(f"\nLogin successful. Welcome, {account.name}!")
            return account
        
        print("\nLogin failed. Invalid username, account number, or PIN.")
        return None

    def transfer(self, sender: BankAccount, recipient_account_number: str, amount: float) -> bool:
        """Transfers money from sender to a recipient account."""
        recipient = self.accounts.get(recipient_account_number)
        
        if not recipient:
            print(f"\nTransfer failed. Account number '{recipient_account_number}' not found.")
            return False
        if recipient.account_number == sender.account_number:
            print("\nTransfer failed. You cannot transfer money to yourself.")
            return False
        if amount <= 0:
            print("\nTransfer amount must be positive.")
            return False
        if amount > sender.get_balance():
            print("\nTransfer failed. Insufficient funds.")
            return False
        
        # Deduct from sender and credit to recipient
        sender._withdraw_for_transfer(amount, recipient.name)
        recipient._deposit_from_transfer(amount, sender.name)
        print(f"\nSuccessfully transferred ${amount:.2f} to {recipient.name} (Account: {recipient_account_number}).")
        print(f"Your new balance: ${sender.get_balance():.2f}")
        return True
