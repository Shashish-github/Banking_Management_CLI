"""
utils.py - Display & Input Utility Functions
=============================================
Provides formatted output helpers and validated input functions
used by the main CLI module.

Separating presentation logic from business logic keeps the codebase
clean and testable.
"""

from datetime import datetime


# ═══════════════════════════════════════════════════════════════════════════════
#  DISPLAY HELPERS
# ═══════════════════════════════════════════════════════════════════════════════

def print_header(title: str, width: int = 60):
    """Print a centered header inside a bordered box."""
    print()
    print("╔" + "═" * (width - 2) + "╗")
    print("║" + title.center(width - 2) + "║")
    print("╚" + "═" * (width - 2) + "╝")


def print_section(title: str, width: int = 60):
    """Print a subtle section divider."""
    print()
    print(f"── {title} " + "─" * max(0, width - len(title) - 4))


def print_success(message: str):
    """Print a success message."""
    print(f"\n  ✅  {message}")


def print_error(message: str):
    """Print an error message."""
    print(f"\n  ❌  {message}")


def print_info(message: str):
    """Print an informational message."""
    print(f"\n  ℹ️   {message}")


def print_warning(message: str):
    """Print a warning message."""
    print(f"\n  ⚠️   {message}")


def print_account_card(account: dict):
    """
    Display a single account's details in a neat card format.
    Accepts a dict as returned by BankAccount.get_account_details().
    """
    status = "Active" if account.get("is_active", True) else "Deactivated"
    created = account.get("created_at", "")
    if isinstance(created, datetime):
        created = created.strftime("%d-%b-%Y %I:%M %p")

    print("  ┌─────────────────────────────────────────────────┐")
    print(f"  │  Account No  : {account['account_number']:<33}│")
    print(f"  │  Name        : {account['first_name']} {account['last_name']:<24}│")
    print(f"  │  Email       : {str(account.get('email', '')):<33}│")
    print(f"  │  Phone       : {str(account.get('phone', '')):<33}│")
    print(f"  │  Address     : {str(account.get('address', ''))[:33]:<33}│")
    print(f"  │  Type        : {str(account.get('account_type', '')):<33}│")
    print(f"  │  Balance     : ₹{float(account.get('balance', 0)):>14,.2f}               │")
    print(f"  │  Status      : {status:<33}│")
    print(f"  │  Opened      : {str(created):<33}│")
    print("  └─────────────────────────────────────────────────┘")


def print_transaction_table(transactions: list):
    """
    Display a list of transactions in a formatted table.
    Each transaction is a dict from BankAccount.get_transaction_history().
    """
    if not transactions:
        print_info("No transactions found.")
        return

    header = f"  {'ID':>6}  {'Type':<12}  {'Amount':>14}  {'Balance After':>14}  {'Date':<20}  {'Description'}"
    print("  " + "─" * 100)
    print(header)
    print("  " + "─" * 100)

    for txn in transactions:
        txn_date = txn.get("txn_timestamp", "")
        if isinstance(txn_date, datetime):
            txn_date = txn_date.strftime("%d-%b-%Y %I:%M %p")

        sign = "+" if txn["txn_type"] == "DEPOSIT" else "-"
        print(
            f"  {txn['txn_id']:>6}  "
            f"{txn['txn_type']:<12}  "
            f"{sign}₹{float(txn['amount']):>12,.2f}  "
            f"₹{float(txn['balance_after']):>13,.2f}  "
            f"{str(txn_date):<20}  "
            f"{txn.get('description', '')}"
        )

    print("  " + "─" * 100)


def print_customer_list(customers: list):
    """Display all customers in a compact table."""
    if not customers:
        print_info("No customers found.")
        return

    header = (
        f"  {'Account No':<20}  {'Name':<25}  {'Type':<10}  "
        f"{'Balance':>14}  {'Status':<10}"
    )
    print("  " + "─" * 90)
    print(header)
    print("  " + "─" * 90)

    for c in customers:
        status = "Active" if c.get("is_active", True) else "Inactive"
        print(
            f"  {c['account_number']:<20}  "
            f"{c['first_name']} {c['last_name']:<18}  "
            f"{c.get('account_type', ''):<10}  "
            f"₹{float(c.get('balance', 0)):>13,.2f}  "
            f"{status:<10}"
        )

    print("  " + "─" * 90)
    print(f"  Total accounts: {len(customers)}")


def print_bank_summary(summary: dict):
    """Display aggregate bank statistics."""
    print("  ┌─────────────────────────────────────────────────┐")
    print(f"  │  Total Active Accounts   : {summary['total_accounts']:>10}          │")
    print(f"  │  Total Deposits Held     : ₹{float(summary['total_deposits']):>16,.2f}    │")
    print(f"  │  Average Balance         : ₹{float(summary['avg_balance']):>16,.2f}    │")
    print(f"  │  Highest Balance         : ₹{float(summary['highest_balance']):>16,.2f}    │")
    print(f"  │  Lowest Balance          : ₹{float(summary['lowest_balance']):>16,.2f}    │")
    print(f"  │  Total Transactions      : {summary['total_transactions']:>10}          │")
    print("  └─────────────────────────────────────────────────┘")


# ═══════════════════════════════════════════════════════════════════════════════
#  INPUT HELPERS (with built-in validation)
# ═══════════════════════════════════════════════════════════════════════════════

def get_validated_input(prompt: str, validator=None, error_msg: str = "Invalid input.") -> str:
    """
    Keep asking until the user provides valid input.
    `validator` is an optional callable that returns True/False.
    """
    while True:
        value = input(prompt).strip()
        if not value:
            print_error("Input cannot be empty.")
            continue
        if validator and not validator(value):
            print_error(error_msg)
            continue
        return value


def get_float_input(prompt: str, min_val: float = 0.0) -> float:
    """Get a positive float from the user with validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
            if value <= min_val:
                print_error(f"Value must be greater than {min_val}.")
                continue
            return value
        except ValueError:
            print_error("Please enter a valid number.")


def get_yes_no(prompt: str) -> bool:
    """Ask a yes/no question and return a boolean."""
    while True:
        answer = input(f"{prompt} (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print_error("Please enter 'y' or 'n'.")
