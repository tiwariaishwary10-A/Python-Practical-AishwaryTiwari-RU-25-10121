# Name        : Aishwary Tiwari
# Roll Number : Your Roll No
# Unit        : 3 - Object-Oriented Programming in Python
# Question No : 3.1 - Multi-Account Banking Application
#
# Concepts    : classes, constructors, encapsulation (private/protected),
#               class variables, @classmethod, @staticmethod, properties
"""Interactive CLI banking system that manages multiple BankAccount objects."""

from datetime import datetime


class InsufficientFundsError(Exception):
    """Raised when a withdrawal/transfer would break the minimum-balance rule."""


class BankAccount:
    # ---------------- class variables (shared by ALL accounts) ----------------
    total_accounts = 0
    interest_rate = 4.0            # % per annum
    MIN_BALANCE = 500.0            # overdraft protection limit

    # ------------------------------ constructor -------------------------------
    def __init__(self, account_number, holder_name, opening_balance=0.0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must be exactly 10 digits.")
        if opening_balance < BankAccount.MIN_BALANCE:
            raise ValueError(f"Opening balance must be at least Rs. {BankAccount.MIN_BALANCE:,.2f}.")

        self._account_number = account_number      # protected  (single underscore)
        self.holder_name = holder_name             # public
        self.__balance = float(opening_balance)    # private    (double underscore)
        self.transactions = []                     # transaction history list

        BankAccount.total_accounts += 1
        self._log("ACCOUNT OPENED", opening_balance, "Opening deposit")

    # ------------------------------- properties ------------------------------
    @property
    def balance(self):                 # read-only access to the private balance
        return self.__balance

    @property
    def account_number(self):          # read-only access to the protected number
        return self._account_number

    # ----------------------------- internal helpers --------------------------
    def _log(self, kind, amount, note=""):
        self.transactions.append({
            "time": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            "type": kind, "amount": amount,
            "balance": self.__balance, "note": note,
        })

    def _credit(self, amount, kind, note):
        self.__balance += amount
        self._log(kind, amount, note)

    def _debit(self, amount, kind, note):
        if amount > self.__balance - BankAccount.MIN_BALANCE:      # overdraft protection
            available = max(self.__balance - BankAccount.MIN_BALANCE, 0)
            raise InsufficientFundsError(
                f"Insufficient funds. Minimum balance Rs. {BankAccount.MIN_BALANCE:,.2f} "
                f"must be maintained. You can withdraw up to Rs. {available:,.2f}.")
        self.__balance -= amount
        self._log(kind, amount, note)

    @staticmethod
    def _check_amount(amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

    # ------------------------------ public methods ---------------------------
    def deposit(self, amount):
        self._check_amount(amount)
        self._credit(amount, "DEPOSIT", "Cash deposit")

    def withdraw(self, amount):
        self._check_amount(amount)
        self._debit(amount, "WITHDRAWAL", "Cash withdrawal")

    def transfer(self, target, amount):
        """Move money from this account to another BankAccount object."""
        if not isinstance(target, BankAccount):
            raise TypeError("Target must be a BankAccount.")
        if target is self:
            raise ValueError("Cannot transfer to the same account.")
        self._check_amount(amount)
        self._debit(amount, "TRANSFER OUT", f"To A/C {target.account_number}")
        target._credit(amount, "TRANSFER IN", f"From A/C {self.account_number}")

    def apply_monthly_interest(self):
        interest = round(self.__balance * BankAccount.interest_rate / 100 / 12, 2)
        self._credit(interest, "INTEREST", f"Monthly interest @ {BankAccount.interest_rate}% p.a.")
        return interest

    def show_history(self):
        print(f"\n  Statement for A/C {self.account_number} ({self.holder_name})")
        print("  " + "-" * 92)
        print(f"  {'Date & Time':<20}{'Type':<16}{'Amount':>12}{'Balance':>14}  Note")
        print("  " + "-" * 92)
        for t in self.transactions:
            print(f"  {t['time']:<20}{t['type']:<16}{t['amount']:>12,.2f}"
                  f"{t['balance']:>14,.2f}  {t['note']}")

    def __str__(self):
        return (f"A/C {self._account_number} | {self.holder_name:<15} | "
                f"Balance: Rs. {self.__balance:>12,.2f}")

    # ----------------------- @classmethod / @staticmethod ---------------------
    @classmethod
    def update_interest_rate(cls, new_rate):
        """Changes the rate for EVERY account (class variable)."""
        if not 0 <= new_rate <= 15:
            raise ValueError("Interest rate must be between 0% and 15%.")
        cls.interest_rate = new_rate

    @staticmethod
    def validate_account_number(number):
        """A valid account number is exactly 10 ASCII digits."""
        return isinstance(number, str) and number.isascii() and number.isdigit() and len(number) == 10


# ==========================================================================
#                              CLI helpers
# ==========================================================================
def read_float(prompt):
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("  [!] Please enter a valid number.")


def pick_account(accounts, prompt="  Enter account number: "):
    number = input(prompt).strip()
    account = accounts.get(number)
    if account is None:
        print("  [!] Account not found.")
    return account


MENU = """
================ BANKING SYSTEM ================
  1. Create new account         6. Transaction history
  2. Deposit                    7. Apply monthly interest
  3. Withdraw                   8. Update interest rate (all accounts)
  4. Transfer                   9. List all accounts
  5. Check balance             10. Encapsulation demo
  0. Exit
------------------------------------------------"""


def main():
    accounts = {}                                   # account number -> BankAccount

    while True:
        print(MENU)
        choice = input("Choice: ").strip()

        try:
            if choice == "1":
                number = input("  New 10-digit account number: ").strip()
                if not BankAccount.validate_account_number(number):
                    print("  [!] Invalid account number (must be exactly 10 digits).")
                    continue
                if number in accounts:
                    print("  [!] Account number already exists.")
                    continue
                name = input("  Account holder name: ").strip() or "Customer"
                opening = read_float("  Opening balance (min Rs. 500): ")
                accounts[number] = BankAccount(number, name, opening)
                print(f"  [OK] Account created. Total accounts: {BankAccount.total_accounts}")

            elif choice == "2":
                acc = pick_account(accounts)
                if acc:
                    acc.deposit(read_float("  Amount to deposit: "))
                    print(f"  [OK] New balance: Rs. {acc.balance:,.2f}")

            elif choice == "3":
                acc = pick_account(accounts)
                if acc:
                    acc.withdraw(read_float("  Amount to withdraw: "))
                    print(f"  [OK] New balance: Rs. {acc.balance:,.2f}")

            elif choice == "4":
                src = pick_account(accounts, "  From account number: ")
                dst = pick_account(accounts, "  To account number  : ") if src else None
                if src and dst:
                    src.transfer(dst, read_float("  Amount to transfer: "))
                    print(f"  [OK] Transferred. {src.account_number} balance: "
                          f"Rs. {src.balance:,.2f} | {dst.account_number} balance: Rs. {dst.balance:,.2f}")

            elif choice == "5":
                acc = pick_account(accounts)
                if acc:
                    print(f"  {acc}")

            elif choice == "6":
                acc = pick_account(accounts)
                if acc:
                    acc.show_history()

            elif choice == "7":
                acc = pick_account(accounts)
                if acc:
                    interest = acc.apply_monthly_interest()
                    print(f"  [OK] Interest Rs. {interest:,.2f} credited. "
                          f"New balance: Rs. {acc.balance:,.2f}")

            elif choice == "8":
                print(f"  Current rate: {BankAccount.interest_rate}%")
                BankAccount.update_interest_rate(read_float("  New interest rate (%): "))
                print(f"  [OK] Rate updated to {BankAccount.interest_rate}% for all accounts.")

            elif choice == "9":
                print(f"\n  Total accounts: {BankAccount.total_accounts} | "
                      f"Interest rate: {BankAccount.interest_rate}%")
                for acc in accounts.values():
                    print("  " + str(acc))

            elif choice == "10":
                acc = pick_account(accounts)
                if acc:
                    print(f"  acc.balance (property)        -> Rs. {acc.balance:,.2f}")
                    print(f"  acc._account_number (protected) -> {acc._account_number}"
                          "  (accessible, but by convention internal)")
                    try:
                        print(acc.__balance)               # private -> name-mangled
                    except AttributeError as err:
                        print(f"  acc.__balance (private)       -> AttributeError: {err}")
                    print(f"  Real mangled name             -> acc._BankAccount__balance "
                          f"= {acc._BankAccount__balance:,.2f}")

            elif choice == "0":
                print("Thank you for banking with us!")
                break
            else:
                print("  [!] Invalid choice.")

        except (ValueError, TypeError, InsufficientFundsError) as err:
            print(f"  [!] Transaction failed: {err}")


if __name__ == "__main__":
    main()
