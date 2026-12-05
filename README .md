Markdown · README.md

# Python Banking App (MySQL)

A command-line banking app built as a learning project. Users can create an account, log in with a hashed password, deposit, withdraw, transfer money to other accounts and view their transaction history. All data is stored in a MySQL database.

## Features

- Account creation with password confirmation
- Login with bcrypt-hashed passwords (5 attempts per login), masked password input
- Deposit, withdraw and transfer (transfers show a summary and ask for confirmation)
- Transaction history, with "transfer in" / "transfer out" labels
- Money handled with Python's `Decimal` (no floating-point errors), maximum 100,000.00 per transaction
- Every input prompt accepts `cancel` to go back

## What I focused on

- **Data integrity:** the schema uses `CHECK` and `FOREIGN KEY` constraints, so the database itself rejects negative balances, zero amounts, transactions pointing to accounts that don't exist, and malformed transaction rows.
- **Concurrency:** transfers use `SELECT ... FOR UPDATE` and lock both accounts in a fixed (sorted) order to avoid deadlocks. Withdrawals use a conditional `UPDATE ... WHERE balance >= amount`, so a balance can never go below zero.
- **Security:** parameterized queries (no SQL injection), bcrypt password hashing with salts, passwords limited to 72 bytes (bcrypt's limit), database credentials kept in a `.env` file that is not committed.
- **Error handling:** expected errors (invalid input, insufficient funds, account not found) show a clear message. Database and unexpected errors are written to `banking_app.log` and the user sees a generic message.

### Testing

I tested the app by running it end to end in a pseudo-terminal (create account, login, deposit, withdraw, transfer, cancel paths, database offline) and by running about 900 simultaneous transfers, deposits and withdrawals against the schema. There were no errors, and the total balance matched the transaction log. These tests were run against MariaDB 10.11. They are not included in this repository, so there is no automated test suite yet.

## Requirements

- Python 3.12 or newer
- MySQL 8.0.16+ or MariaDB 10.2+ (older versions ignore `CHECK` constraints)
- Git

## Setup

### 1. Clone the repository

```powershell
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```

### 2. Create a virtual environment and install the dependencies

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

On macOS / Linux, activate it with `source .venv/bin/activate` instead.

### 3. Create the database

The file `banking_app.sql` creates the `banking_app` database and its two tables (`accounts` and `transactions`). Run it **once** using either method:

**Option A: MySQL Workbench**

1. Open MySQL Workbench and connect to your local server.
2. Open `banking_app.sql` (File > Open SQL Script).
3. Click the lightning bolt icon to run the whole script.

**Option B: MySQL Command Line Client**

1. Open the MySQL Command Line Client (or run `mysql -u root -p` if `mysql` is on your PATH) and enter your password.
2. Run the script with `source`. Use forward slashes in the path:

```sql
source C:/full/path/to/banking_app.sql
```

3. Check that it worked:

```sql
use banking_app;
show tables;
```

You should see `accounts` and `transactions`.

> The script starts with `create database banking_app;`, so running it a second time fails with "database exists". To start over, run `drop database banking_app;` first.
> 
> In PowerShell, `mysql -u root -p < banking_app.sql` does not work (PowerShell does not support `<`). Use one of the options above.

### 4. Configure the database connection

Copy the example file and fill in your MySQL details:

```powershell
copy .env.example .env
```

Then edit `.env`:

```
DB_HOST=localhost
DB_USER=your_mysql_user
DB_PASSWORD=your_mysql_password
DB_NAME=banking_app
```

`.env` is listed in `.gitignore`, so your password is never committed.

### 5. Run the app

```powershell
python main.py
```

## Usage

1. Choose **1. Create an account**, enter a two-word name and a password (8 to 72 bytes, no spaces). You will get an account ID. **Save it**, because you need it to log in.
2. Choose **2. Log in** and enter your account ID and password.
3. From the account menu you can check your balance, deposit, withdraw, transfer to another account ID, view your history, or log out.

To try a transfer, create two accounts, deposit money into one, and send it to the other using its account ID.

Press Ctrl+C at any time to exit.

## Project structure

| File | Purpose |
| --- | --- |
| `main.py` | Menus, user flow and error handling |
| `bank.py` | `Bank` and `BankAccount` classes, input helpers, password hashing |
| `database.py` | All SQL queries and transactions |
| `validators.py` | Input validation (amounts, names, IDs, passwords) |
| `banking_app.sql` | Database schema |
| `.env.example` | Template for database settings |
| `requirements.txt` | Python dependencies |

## Database schema

**accounts**

| Column | Type | Notes |
| --- | --- | --- |
| `account_id` | CHAR(36) | Primary key (UUID) |
| `owner` | VARCHAR(100) | Not null |
| `balance` | DECIMAL(12,2) | Default 0.00, `CHECK (balance >= 0)` |
| `password_hash` | VARCHAR(255) | bcrypt hash, not null |
| `created_at` | TIMESTAMP | Default current time |

**transactions**

| Column | Type | Notes |
| --- | --- | --- |
| `transaction_id` | BIGINT | Primary key, auto increment |
| `transaction_type` | ENUM | `deposit`, `withdraw` or `transfer` |
| `amount` | DECIMAL(12,2) | `CHECK (amount > 0)` |
| `account_id` | CHAR(36) | Foreign key, used for deposits and withdrawals |
| `sender_id` | CHAR(36) | Foreign key, used for transfers |
| `receiver_id` | CHAR(36) | Foreign key, used for transfers |
| `time_of_transaction` | TIMESTAMP | Default current time |

A `CHECK` constraint makes sure deposits and withdrawals have only an `account_id`, and transfers have only a sender and a receiver.

## Known limitations

- The 5-try login limit applies per login attempt. It resets if you go back and start the login again, so it is not a real account lockout.
- An unknown account ID is rejected before the password prompt, so someone could tell which account IDs exist.
- Names must be exactly two words using the letters A to Z (no hyphens, accents or middle names).
- Command-line only, no automated test suite yet.
- Not intended for real money. This is a learning project.

## Possible next steps

- Add automated tests (pytest)
- Track failed login attempts in the database for a real lockout
- Add a web or GUI front end

## License

This project is for learning purposes. Add a license file (for example MIT) if you want others to reuse it.