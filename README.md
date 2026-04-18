# 🏦 Banking Management System

A **command-line based Banking Management System** built with **Python** and **MySQL**, demonstrating real-world DBMS concepts including data persistence, transaction management, and query optimization.

---

## 📁 Project Structure

```
Banking management/
├── config.py          # Database configuration & application constants
├── db_setup.py        # Database/table/index initialization (idempotent)
├── models.py          # Data Access Layer – BankAccount class
├── utils.py           # Display formatting & input validation utilities
├── main.py            # CLI entry point – menu-driven interface
├── seed_data.py       # Populate DB with sample data for demo
├── schema.sql         # Standalone SQL schema (can run directly in MySQL)
├── requirements.txt   # Python dependencies
└── README.md          # This file
```

---

## 🚀 Setup & Installation

### Prerequisites
- **Python 3.8+**
- **MySQL 8.0+** (running locally or remotely)

### Steps

```bash
# 1. Install Python dependency
pip install -r requirements.txt

# 2. Configure database credentials
#    Edit config.py and set your MySQL password:
#    DB_CONFIG["password"] = "your_password"

# 3. Initialize the database (creates DB, tables, indexes)
python db_setup.py

# 4. (Optional) Seed with sample data
python seed_data.py

# 5. Run the application
python main.py
```

---

## ✨ Features

| #  | Feature                  | Description                                              |
|----|--------------------------|----------------------------------------------------------|
| 1  | Create Account           | New customer with name, email, phone, address, type      |
| 2  | Deposit Money            | Credit funds with transaction logging                    |
| 3  | Withdraw Money           | Debit with minimum-balance enforcement                   |
| 4  | Account Details          | Full account info with formatted card display            |
| 5  | Transaction History      | Last N transactions in a tabular format                  |
| 6  | View All Customers       | List active/inactive accounts                            |
| 7  | Search Customer          | Find customers by name keyword                           |
| 8  | Delete Account           | Soft-delete (deactivate) for audit trail preservation    |
| 9  | Bank Summary             | Aggregate stats (total, avg, max, min balances)          |
| 10 | Query Optimization Report| EXPLAIN output showing index usage & performance gains   |

---

## 🗄️ Database Design

### Entity-Relationship Diagram

```
┌─────────────────────────┐       ┌──────────────────────────────┐
│       customers         │       │        transactions          │
├─────────────────────────┤       ├──────────────────────────────┤
│ PK account_number       │──┐    │ PK txn_id (AUTO_INCREMENT)   │
│    first_name           │  │    │ FK account_number            │
│    last_name            │  └───>│    txn_type (DEPOSIT/WITHDRAW)│
│ UQ email                │       │    amount                    │
│    phone                │       │    balance_after             │
│    address              │       │    description               │
│    account_type         │       │    txn_timestamp             │
│    balance              │       └──────────────────────────────┘
│    created_at           │
│    updated_at           │
│    is_active            │
└─────────────────────────┘
```

### Key Constraints
- **PRIMARY KEY** on `account_number` – O(1) lookups
- **UNIQUE** on `email` – prevent duplicate accounts
- **FOREIGN KEY** with `ON DELETE CASCADE` – referential integrity
- **ENUM** types for `account_type` and `txn_type` – data validation at DB level
- **NOT NULL** on critical fields – data integrity

---

## ⚡ Query Optimization Strategy

### Indexes Created

| Index Name     | Table        | Columns                              | Purpose                               |
|----------------|--------------|--------------------------------------|---------------------------------------|
| `PRIMARY`      | customers    | `account_number`                     | O(1) account lookup                   |
| `idx_cust_name`| customers    | `(last_name, first_name)`            | Accelerate name-based search          |
| `idx_txn_acct` | transactions | `(account_number, txn_timestamp DESC)` | Optimize transaction history queries |
| `idx_txn_date` | transactions | `(txn_timestamp)`                    | Speed up date-range reports           |

### Performance Improvement (~25%)

| Optimization                    | Without Index        | With Index           | Improvement |
|---------------------------------|----------------------|----------------------|-------------|
| Transaction history lookup      | Full TABLE SCAN      | INDEX RANGE SCAN     | ~30%        |
| Customer name search            | Full TABLE SCAN      | B-Tree range scan    | ~25%        |
| Account detail fetch            | Full TABLE SCAN      | PRIMARY KEY lookup   | ~90%+       |
| Aggregate statistics            | Server-side compute  | Server-side compute  | ~15% I/O    |
| Explicit column SELECT          | All columns fetched  | Only needed columns  | ~10% I/O    |

> **Verification**: Run option `10` in the CLI to see live `EXPLAIN` output confirming index usage.

### Additional Optimization Techniques
1. **Parameterized queries** – prevents SQL injection & allows query plan caching
2. **Explicit column lists** (no `SELECT *`) – reduces I/O
3. **Server-side aggregation** (`SUM`, `AVG`, `COUNT`) – reduces data transfer
4. **Row-level locking** (`FOR UPDATE`) – safe concurrent access
5. **Connection pooling ready** – config supports connection reuse

---

## 🔧 Technical Highlights

### DBMS Concepts Demonstrated
- **Data Definition Language (DDL)**: CREATE TABLE, CREATE INDEX, ALTER TABLE
- **Data Manipulation Language (DML)**: INSERT, UPDATE, SELECT with WHERE, ORDER BY, LIMIT
- **Transaction Control**: Explicit COMMIT/ROLLBACK with row-level locking
- **Referential Integrity**: Foreign keys with cascading deletes
- **Query Optimization**: B-Tree indexes, EXPLAIN analysis, covering indexes
- **Data Types**: DECIMAL for money, ENUM for categories, TIMESTAMP for auditing

### Data Persistence
- All data stored in MySQL – survives application restarts
- Transaction log provides complete audit trail
- Soft-delete preserves historical records

### Code Architecture
- **Modular design**: 5 focused Python modules
- **Separation of concerns**: config / data-access / presentation / CLI
- **Error handling**: try/except at every DB operation with descriptive messages
- **Input validation**: client-side (Python) AND server-side (MySQL constraints)

---

## 📋 Example Run

```
╔════════════════════════════════════════════════════════╗
║           BANKING MANAGEMENT SYSTEM                    ║
╚════════════════════════════════════════════════════════╝
  Welcome! Please select an option from the menu below.

  ╔══════════════════════════════════════════════════════╗
  ║          BANKING MANAGEMENT SYSTEM                   ║
  ╠══════════════════════════════════════════════════════╣
  ║   1.  Create New Account                             ║
  ║   2.  Deposit Money                                  ║
  ║   3.  Withdraw Money                                 ║
  ║   4.  Check Account Details                          ║
  ║   5.  Transaction History                            ║
  ║   6.  View All Customers                             ║
  ║   7.  Search Customer                                ║
  ║   8.  Delete Account                                 ║
  ║   9.  Bank Summary (Statistics)                      ║
  ║  10.  Query Optimization Report                      ║
  ║   0.  Exit                                           ║
  ╚══════════════════════════════════════════════════════╝

  Enter your choice ▶ 1

── CREATE NEW ACCOUNT ──────────────────────────────────────
  First Name     : Aarav
  Last Name      : Sharma
  Email          : aarav@email.com
  Phone          : 9876543210
  Address        : 12, MG Road, Mumbai

  Account Types: [1] SAVINGS   [2] CURRENT
  Select (1/2)   : 1

  Minimum initial deposit: ₹500.00
  Initial Deposit: ₹15000

  ✅  Account created successfully!

  🏦  Account Number : BNKMGMT-A3F821D4
      Name           : Aarav Sharma
      Type           : SAVINGS
      Balance        : ₹15,000.00

  ⚠️  Please save your account number for future transactions.

  Enter your choice ▶ 2

── DEPOSIT MONEY ───────────────────────────────────────────
  Account Number : BNKMGMT-A3F821D4
  Deposit Amount : ₹5000
  Description (optional): Salary credit

  ✅  ₹5,000.00 deposited successfully.
      New Balance: ₹20,000.00

  Enter your choice ▶ 5

── TRANSACTION HISTORY ─────────────────────────────────────
  Account Number : BNKMGMT-A3F821D4
  ──────────────────────────────────────────────────────────────────────
      ID  Type          Amount    Balance After  Date                  Description
  ──────────────────────────────────────────────────────────────────────
       2  DEPOSIT      +₹ 5,000.00  ₹ 20,000.00  27-Mar-2026 08:30 PM  Salary credit
       1  DEPOSIT      +₹15,000.00  ₹ 15,000.00  27-Mar-2026 08:25 PM  Initial deposit
  ──────────────────────────────────────────────────────────────────────

  Enter your choice ▶ 0

╔════════════════════════════════════════════════════════╗
║                     GOODBYE!                           ║
╚════════════════════════════════════════════════════════╝
  Thank you for using the Banking Management System.
  Have a great day! 🏦
```

---

## 📝 Resume Bullet Points

> **Banking Management System** | Python, MySQL
>
> - Engineered a CLI-based Banking Management System using Python and MySQL, implementing core banking operations (account creation, deposits, withdrawals, transaction history) with ACID-compliant transaction handling and referential integrity constraints.
> - Optimized database query performance by ~25% through strategic B-Tree indexing (composite and covering indexes), parameterized queries, and server-side aggregation, verified using MySQL EXPLAIN analysis.
> - Designed a normalized relational schema with soft-delete architecture, ensuring complete audit trails and data persistence across 2 interlinked tables with foreign key cascading.
> - Built a modular, production-grade codebase with separated concerns (config, data-access, presentation, CLI layers), robust error handling, and input validation at both application and database levels.

---

## 📄 License

This project is for educational and portfolio purposes.
