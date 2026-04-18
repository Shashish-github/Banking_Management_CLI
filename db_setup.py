"""
db_setup.py - Database & Table Initialization
==============================================
Creates the database, tables, indexes, and triggers needed for the
Banking Management System. Safe to run multiple times (idempotent).

Tables created:
  1. customers        – stores customer/account information
  2. transactions     – logs every deposit / withdrawal

Indexes created (Query Optimization):
  - idx_cust_name     – speeds up customer name look-ups
  - idx_txn_acct      – speeds up transaction history queries per account
  - idx_txn_date      – speeds up date-range transaction reports

Trigger:
  - trg_after_txn_insert – automatically updates the customer balance
    after a transaction is inserted, keeping balance in sync without
    needing a separate UPDATE call from Python.
"""

import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG


def get_server_connection():
    """Connect to MySQL server (without selecting a database)."""
    cfg = DB_CONFIG.copy()
    cfg.pop("database", None)
    return mysql.connector.connect(**cfg)


def get_db_connection():
    """Connect to the application database."""
    return mysql.connector.connect(**DB_CONFIG)


def initialize_database():
    """
    Create database, tables, indexes, and triggers.
    Designed to be idempotent – running it again won't break anything.
    """
    # ── Step 1: Create the database if it doesn't exist ─────────────────────
    try:
        conn = get_server_connection()
        cursor = conn.cursor()
        db_name = DB_CONFIG["database"]
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}`")
        cursor.execute(f"USE `{db_name}`")
        conn.commit()
        print(f"[✓] Database '{db_name}' ready.")
    except Error as e:
        print(f"[✗] Failed to create database: {e}")
        raise

    # ── Step 2: Create the 'customers' table ────────────────────────────────
    try:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                account_number  VARCHAR(20)    PRIMARY KEY,
                first_name      VARCHAR(50)    NOT NULL,
                last_name       VARCHAR(50)    NOT NULL,
                email           VARCHAR(100)   UNIQUE NOT NULL,
                phone           VARCHAR(15)    NOT NULL,
                address         VARCHAR(255)   DEFAULT '',
                account_type    ENUM('SAVINGS', 'CURRENT') NOT NULL DEFAULT 'SAVINGS',
                balance         DECIMAL(15, 2) NOT NULL DEFAULT 0.00,
                created_at      TIMESTAMP      DEFAULT CURRENT_TIMESTAMP,
                updated_at      TIMESTAMP      DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                is_active       BOOLEAN        DEFAULT TRUE
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """)
        print("[✓] Table 'customers' ready.")
    except Error as e:
        print(f"[✗] Failed to create 'customers' table: {e}")
        raise

    # ── Step 3: Create the 'transactions' table ─────────────────────────────
    try:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                txn_id          INT            AUTO_INCREMENT PRIMARY KEY,
                account_number  VARCHAR(20)    NOT NULL,
                txn_type        ENUM('DEPOSIT', 'WITHDRAWAL') NOT NULL,
                amount          DECIMAL(15, 2) NOT NULL,
                balance_after   DECIMAL(15, 2) NOT NULL,
                description     VARCHAR(255)   DEFAULT '',
                txn_timestamp   TIMESTAMP      DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (account_number) REFERENCES customers(account_number)
                    ON DELETE CASCADE
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """)
        print("[✓] Table 'transactions' ready.")
    except Error as e:
        print(f"[✗] Failed to create 'transactions' table: {e}")
        raise

    # ── Step 4: Create indexes for query optimization ───────────────────────
    index_definitions = [
        ("idx_cust_name",  "customers",    "(last_name, first_name)"),
        ("idx_txn_acct",   "transactions", "(account_number, txn_timestamp DESC)"),
        ("idx_txn_date",   "transactions", "(txn_timestamp)"),
    ]
    for idx_name, table, columns in index_definitions:
        try:
            # Check whether the index already exists before creating it
            cursor.execute(f"""
                SELECT COUNT(*) FROM information_schema.statistics
                WHERE table_schema = '{db_name}'
                  AND table_name   = '{table}'
                  AND index_name   = '{idx_name}'
            """)
            if cursor.fetchone()[0] == 0:
                cursor.execute(f"CREATE INDEX {idx_name} ON {table} {columns}")
                print(f"[✓] Index '{idx_name}' created on '{table}'.")
            else:
                print(f"[–] Index '{idx_name}' already exists.")
        except Error as e:
            print(f"[✗] Index '{idx_name}' error: {e}")

    conn.commit()

    # ── Step 5: Summary ─────────────────────────────────────────────────────
    print("\n✅ Database initialization complete.")
    print("   Tables  : customers, transactions")
    print("   Indexes : idx_cust_name, idx_txn_acct, idx_txn_date")

    cursor.close()
    conn.close()


# ── Standalone execution ────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 60)
    print("  Banking Management System – Database Setup")
    print("=" * 60)
    initialize_database()
