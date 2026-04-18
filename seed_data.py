"""
seed_data.py - Populate Database with Sample Data
===================================================
Inserts realistic sample customers and transactions so you
can immediately demo every feature of the system.

Run this AFTER db_setup.py:
    python db_setup.py
    python seed_data.py
"""

from models import BankAccount


def seed():
    """Insert sample accounts and perform demo transactions."""
    print("=" * 60)
    print("  Seeding sample data...")
    print("=" * 60)

    # ── Create sample accounts ──────────────────────────────────────────────
    accounts = []

    sample_customers = [
        ("Aarav", "Sharma", "aarav.sharma@email.com", "9876543210", "12, MG Road, Mumbai", "SAVINGS", 15000),
        ("Priya", "Patel", "priya.patel@email.com", "9876543211", "45, Park Street, Delhi", "CURRENT", 50000),
        ("Rahul", "Verma", "rahul.verma@email.com", "9876543212", "78, Residency Road, Bangalore", "SAVINGS", 8000),
        ("Sneha", "Gupta", "sneha.gupta@email.com", "9876543213", "23, Civil Lines, Jaipur", "SAVINGS", 25000),
        ("Vikram", "Singh", "vikram.singh@email.com", "9876543214", "56, Mall Road, Chandigarh", "CURRENT", 100000),
    ]

    for first, last, email, phone, addr, acc_type, deposit in sample_customers:
        try:
            result = BankAccount.create_account(first, last, email, phone, addr, acc_type, deposit)
            accounts.append(result)
            print(f"  ✓ Created account for {first} {last} → {result['account_number']}")
        except ValueError as e:
            print(f"  ✗ Skipped {first} {last}: {e}")

    if len(accounts) < 2:
        print("\n  Not enough accounts created to demo transactions.")
        return

    # ── Perform sample transactions ─────────────────────────────────────────
    print("\n  Performing sample transactions...\n")

    # Deposits
    BankAccount.deposit(accounts[0]["account_number"], 5000, "Salary credit")
    print(f"  ✓ Deposited ₹5,000 into {accounts[0]['account_number']}")

    BankAccount.deposit(accounts[1]["account_number"], 20000, "Business income")
    print(f"  ✓ Deposited ₹20,000 into {accounts[1]['account_number']}")

    BankAccount.deposit(accounts[2]["account_number"], 3000, "Freelance payment")
    print(f"  ✓ Deposited ₹3,000 into {accounts[2]['account_number']}")

    # Withdrawals
    BankAccount.withdraw(accounts[0]["account_number"], 2000, "ATM withdrawal")
    print(f"  ✓ Withdrew ₹2,000 from {accounts[0]['account_number']}")

    BankAccount.withdraw(accounts[1]["account_number"], 10000, "Rent payment")
    print(f"  ✓ Withdrew ₹10,000 from {accounts[1]['account_number']}")

    BankAccount.withdraw(accounts[3]["account_number"], 5000, "Online purchase")
    print(f"  ✓ Withdrew ₹5,000 from {accounts[3]['account_number']}")

    # More deposits to build history
    BankAccount.deposit(accounts[0]["account_number"], 12000, "Bonus credit")
    print(f"  ✓ Deposited ₹12,000 into {accounts[0]['account_number']}")

    BankAccount.deposit(accounts[4]["account_number"], 50000, "Investment return")
    print(f"  ✓ Deposited ₹50,000 into {accounts[4]['account_number']}")

    print("\n✅ Sample data seeded successfully!")
    print(f"   Created {len(accounts)} accounts with multiple transactions.")
    print("   Run 'python main.py' to start the system.\n")


if __name__ == "__main__":
    seed()
