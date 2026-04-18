"""
config.py - Database Configuration Module
==========================================
Centralizes all database connection parameters.
Uses environment variables with sensible defaults for local development.
"""

import os

# ─── Database Connection Settings ─────────────────────────────────────────────
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", "your_password"),       # ← Set your MySQL root password here or via env var
    "database": os.getenv("DB_NAME", "bank_mgmt"),
    "port": int(os.getenv("DB_PORT", 3306)),
    "autocommit": False,                             # We handle commits explicitly for transaction safety
    "connection_timeout": 10,
}

# ─── Application Constants ────────────────────────────────────────────────────
MIN_INITIAL_DEPOSIT = 500.00          # Minimum opening balance (INR)
MIN_BALANCE = 100.00                  # Minimum balance to maintain after withdrawal
ACCOUNT_NUMBER_PREFIX = "BNKMGMT"     # Prefix for generated account numbers
MAX_TRANSACTION_HISTORY = 50          # Max recent transactions shown at once
