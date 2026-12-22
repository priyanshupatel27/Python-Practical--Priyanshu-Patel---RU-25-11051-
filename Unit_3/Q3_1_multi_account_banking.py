# Name: Priyanshu Patel
# Roll No: RU-25-11051
# Unit: 3
# Question No: 3.1
# Program: Multi-Account Banking Application


class BankAccount:
    _total_accounts = 0          # class variable: number of accounts opened
    _interest_rate = 4.0         # class variable: bank interest rate (percent per year)
    OVERDRAFT_LIMIT = 1000       # class constant: maximum negative balance allowed

    def __init__(self, owner, account_number, opening_balance=0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must be 6 to 12 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self.owner = owner
        self._account_number = account_number     # protected attribute
        self.__balance = float(opening_balance)   # private attribute
        self._transactions = []
        BankAccount._total_accounts += 1

    @property
    def account_number(self):
        return self._account_number

    @property
    def balance(self):
        return self.__balance

    @property
    def history(self):
        return tuple(self._transactions)

    def _record(self, text):
        self._transactions.append(f"{text} | balance {self.__balance:,.2f}")

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        self._record(f"Deposit    +{amount:,.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if self.__balance - amount < -BankAccount.OVERDRAFT_LIMIT:
            raise ValueError(
                f"Overdraft protection: limit of {BankAccount.OVERDRAFT_LIMIT:,} would be exceeded."
            )
        self.__balance -= amount
        self._record(f"Withdraw   -{amount:,.2f}")

    def transfer(self, target, amount):
        if not isinstance(target, BankAccount):
            raise TypeError("Transfer target must be a BankAccount.")
        if target is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)           # raises before any money moves if invalid
        target.deposit(amount)
        self._transactions[-1] += f" (transfer to {target.account_number})"
        target._transactions[-1] += f" (transfer from {self.account_number})"

    def apply_interest(self):
        if self.__balance > 0:
            interest = self.__balance * BankAccount._interest_rate / 100
            self.__balance += interest
            self._record(f"Interest   +{interest:,.2f}")

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls._interest_rate = rate

    @classmethod
    def get_interest_rate(cls):
        return cls._interest_rate

    @classmethod
    def total_accounts(cls):
        return cls._total_accounts

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6 <= len(number) <= 12

    def __str__(self):
        return f"[{self._account_number}] {self.owner}: balance {self.__balance:,.2f}"


def read_amount(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid amount. Enter a number.")


def find_account(accounts, prompt):
    number = input(prompt).strip()
    if number not in accounts:
        print("No account found with that number.")
        return None
    return accounts[number]


def main():
    accounts = {}
    while True:
        print("\n========== Multi-Account Banking ==========")
        print("1. Open new account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer between accounts")
        print("5. Show account details & history")
        print("6. Set bank interest rate")
        print("7. Apply interest to all accounts")
        print("8. Bank summary")
        print("0. Exit")
        choice = input("Enter choice: ").strip()

        try:
            if choice == "0":
                print("Thank you for banking with us.")
                break
            elif choice == "1":
                number = input("Account number (6-12 digits): ").strip()
                owner = input("Account holder name: ").strip()
                opening = read_amount("Opening balance: ")
                if number in accounts:
                    print("An account with this number already exists.")
                else:
                    accounts[number] = BankAccount(owner, number, opening)
                    print("Account opened:", accounts[number])
            elif choice == "2":
                account = find_account(accounts, "Account number: ")
                if account:
                    account.deposit(read_amount("Deposit amount: "))
                    print("Deposit successful:", account)
            elif choice == "3":
                account = find_account(accounts, "Account number: ")
                if account:
                    account.withdraw(read_amount("Withdrawal amount: "))
                    print("Withdrawal successful:", account)
            elif choice == "4":
                source = find_account(accounts, "From account number: ")
                target = find_account(accounts, "To account number: ")
                if source and target:
                    source.transfer(target, read_amount("Transfer amount: "))
                    print("Transfer successful.")
                    print(" ", source)
                    print(" ", target)
            elif choice == "5":
                account = find_account(accounts, "Account number: ")
                if account:
                    print(account)
                    print("Transaction history:")
                    for entry in account.history:
                        print("  ", entry)
            elif choice == "6":
                BankAccount.set_interest_rate(read_amount("New interest rate (%): "))
                print(f"Interest rate updated to {BankAccount.get_interest_rate()}%.")
            elif choice == "7":
                for account in accounts.values():
                    account.apply_interest()
                print("Interest applied to all accounts with positive balances.")
            elif choice == "8":
                print(f"Total accounts : {BankAccount.total_accounts()}")
                print(f"Interest rate  : {BankAccount.get_interest_rate()}%")
                for account in accounts.values():
                    print(" ", account)
            else:
                print("Invalid choice.")
        except (ValueError, TypeError) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
