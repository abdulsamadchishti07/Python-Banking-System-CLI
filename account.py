import datetime

class Transaction:
    """Represents a single bank transaction."""
    def __init__(self, amount: float, transaction_type: str):
        self.amount = amount
        self.transaction_type = transaction_type
        self.timestamp = datetime.datetime.now()

    def __str__(self):
        return f"[{self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}] {self.transaction_type.capitalize()}: ${self.amount:.2f}"


class BankAccount:
    """Represents a generic bank account, demonstrating encapsulation."""
    
    def __init__(self, account_number: str, name: str, initial_deposit: float, pin: str):
        self.account_number = account_number
        self.name = name
        # Private attributes for sensitive data
        self.__balance = initial_deposit
        self.__pin = pin
        self.__transactions = []

        if initial_deposit > 0:
            self._add_transaction(initial_deposit, "initial deposit")

    def verify_pin(self, pin_to_check: str) -> bool:
        """Verifies if the provided PIN is correct."""
        return self.__pin == pin_to_check

    def get_balance(self) -> float:
        """Returns the current account balance."""
        return self.__balance

    def to_dict(self):
        """Returns a dictionary representation of the account for saving."""
        return {
            "Account Number": self.account_number,
            "Name": self.name,
            "Balance": self.__balance,
            "PIN": self.__pin
        }

    def deposit(self, amount: float) -> bool:
        """Deposits a positive amount into the account."""
        if amount <= 0:
            print("Deposit amount must be positive.")
            return False
        
        self.__balance += amount
        self._add_transaction(amount, "deposit")
        print(f"Successfully deposited ${amount:.2f}. New balance: ${self.__balance:.2f}")
        return True

    def withdraw(self, amount: float) -> bool:
        """Withdraws an amount if sufficient funds exist."""
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False
        if amount > self.__balance:
            print("Insufficient funds.")
            return False
        
        self.__balance -= amount
        self._add_transaction(amount, "withdrawal")
        print(f"Successfully withdrew ${amount:.2f}. New balance: ${self.__balance:.2f}")
        return True

    def _add_transaction(self, amount: float, trans_type: str):
        """Protected method to log a transaction."""
        transaction = Transaction(amount, trans_type)
        self.__transactions.append(transaction)

    def _withdraw_for_transfer(self, amount: float, recipient_name: str):
        """Internal: deducts funds for a transfer without printing a generic message."""
        self.__balance -= amount
        self._add_transaction(amount, f"transfer to {recipient_name}")

    def _deposit_from_transfer(self, amount: float, sender_name: str):
        """Internal: credits funds from a transfer without printing a generic message."""
        self.__balance += amount
        self._add_transaction(amount, f"transfer from {sender_name}")

    def print_transaction_history(self):
        """Prints the history of all transactions."""
        print(f"\n--- Transaction History for {self.name} ---")
        if not self.__transactions:
            print("No transactions found.")
        else:
            for t in self.__transactions:
                print(t)
        print("---------------------------------------")
