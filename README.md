

# Python Banking System
![Python](https://img.shields.io/badge/Python-3.12%2B-blue) ![MySQL](https://img.shields.io/badge/MySQL-8.0.16%2B-orange) ![Status](https://img.shields.io/badge/status-learning%20project-lightgrey)

A command-line banking simulation built with **Python and MySQL**.

This project lets users create accounts, log in, manage fictional balances, transfer money, and view transaction history. I built it to practice object-oriented programming, database transactions, input validation, and password hashing.

> **Educational use only:** This application simulates banking operations with fictional money. It is not intended for real financial transactions or production use.

## Demo

**Creating an account**

<img width="750" height="350" alt="Account_creation" src="https://github.com/user-attachments/assets/fd5250c2-6da4-42b1-8a87-75a7006adbb5" />


**Transferring money, with confirmation**

<img width="750" height="422" alt="transfer_full" src="https://github.com/user-attachments/assets/f1592872-3223-4ae8-8f77-6464a8fcc9c9" />


**Transaction history**

<img width="722" height="422" alt="show_history" src="https://github.com/user-attachments/assets/574e8ddd-12f1-4c07-a736-8b3721f33100" />


## Table of Contents

- [Features](#features)
- [Technologies](#technologies)
- [Getting Started](#getting-started)
- [Using the Application](#using-the-application)
- [Input Rules](#input-rules)
- [Project Structure](#project-structure)
- [Database Design](#database-design)
- [Implementation Highlights](#implementation-highlights)
- [Known Limitations](#known-limitations)
- [What I Learned](#what-i-learned)

## Features

- **Account creation** with a generated UUID account ID.
- **Password confirmation** during registration.
- **Masked password entry** and bcrypt password hashing.
- **Login** with a five-attempt counter per login session.
- **Balance display** for the logged-in account.
- **Deposits and withdrawals** with amount validation.
- **Transfers** between accounts, with a confirmation summary.
- **Transaction history** showing deposits, withdrawals, and incoming or outgoing transfers.
- **Cancellation** at supported prompts.
- **Database error logging** to `banking_app.log`.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Application logic and command-line interface |
| MySQL | Persistent account and transaction storage |
| MySQL Connector/Python | Communication with the database |
| bcrypt | Password hashing and verification |
| python-dotenv | Loading local database configuration |
| pwinput | Masked password entry |
| Decimal | Decimal arithmetic for monetary values |
| UUID | Generating account identifiers |

## Getting Started

### Prerequisites

- Python **3.12 or newer**
- MySQL **8.0.16 or newer**
- Git, or a downloaded copy of this repository
- A running MySQL server and suitable database credentials

### 1. Clone the repository

```bash
git clone https://github.com/begginer-art/python-banking-system.git
cd python-banking-system
cd "banking app"
```

The application files are inside the `banking app` directory. Run the remaining commands from that directory. The quotes are needed because the folder name contains a space.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it using the command for your terminal. When it is active, your prompt starts with `(.venv)`.

**Windows PowerShell:**

```powershell
Set-ExecutionPolicy -Scope Process RemoteSigned
.\.venv\Scripts\Activate.ps1
```

The first line allows PowerShell to run the activation script. It only affects the current window. Without it, activation may fail with "running scripts is disabled on this system".

**macOS or Linux:**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Create the database

The `banking_app.sql` file contains the database setup. It creates the `banking_app` database and the `accounts` and `transactions` tables.

**Using MySQL Workbench:**

1. Connect to your MySQL server.
2. Open `banking_app.sql`.
3. Review and execute the script.

**Using the MySQL command-line client:**

Connect using a MySQL account with permission to create the database:

```bash
mysql -u your_mysql_user -p
```

Then run the script using its full path:

```sql
SOURCE /full/path/to/banking_app.sql;
```

On Windows, use forward slashes in the path:

```sql
SOURCE C:/full/path/to/banking_app.sql;
```

Confirm that the tables exist:

```sql
USE banking_app;
SHOW TABLES;
```

You should see:

```text
accounts
transactions
```

> **Windows notes:**
> - If PowerShell says `mysql` is not recognized, the MySQL `bin` folder is not on your PATH. Open the **MySQL Command Line Client** or **MySQL Workbench** instead.
> - In PowerShell, `mysql -u root -p < banking_app.sql` does not work, because PowerShell does not support the `<` operator. Use `SOURCE` inside the MySQL client as shown above.

> **Running the script twice fails.** The script begins with `create database banking_app;`, so a second run stops with a "database exists" error. To start over, run `DROP DATABASE banking_app;` and then run the script again. **This permanently deletes all accounts and transactions.**
>
> The SQL file is intended for initial setup. It is not a migration script for an existing database. Do not delete existing tables unless their contents are disposable.

### 5. Configure your database connection

Create a file named `.env` alongside `main.py`, using `.env.example` as a template.

**Windows (PowerShell or Command Prompt):**

```powershell
copy .env.example .env
```

**macOS or Linux:**

```bash
cp .env.example .env
```

Then open `.env` in a text editor and fill in your values:

```dotenv
DB_HOST=localhost
DB_USER=your_mysql_user
DB_PASSWORD=your_mysql_password
DB_NAME=banking_app
```

Replace the placeholders with your local database settings. `DB_NAME` must be `banking_app`, the name the SQL script creates.

### 6. Start the application

```bash
python main.py
```

If something goes wrong with the database, the full error is written to `banking_app.log` in the same folder.

## Using the Application

### Main menu

```text
1. Create an account
2. Log in
3. Exit
```

### Create an account

1. Select **Create an account**.
2. Enter your name.
3. Enter and confirm your password.
4. Save the generated account ID.

New accounts start with a balance of **0.00**.

You need your account ID and password to log in. Account recovery is not currently available.

### Log in

Select **Log in**, then enter your account ID and password.

Enter `0` at the account ID prompt to return to the main menu, or enter `cancel` at the password prompt.

### Account menu

```text
1. Check balance
2. Deposit money
3. Withdraw money
4. Transfer money
5. Transaction history
6. Log out
```

### Transfer money

1. Enter the transfer amount.
2. Enter the recipient's account ID.
3. Review the recipient and amount.
4. Confirm or cancel the transfer.

To try this workflow, create two fictional accounts, deposit funds into one, and transfer money to the other.

### View transaction history

History entries show the transaction ID, type, amount, and timestamp.

Transfers also show the other account's name and ID, with an incoming or outgoing label.

## Input Rules

| Input | Rules |
|---|---|
| Name | Exactly two words containing the letters A–Z, separated by one space |
| Password | At least 8 characters, no literal spaces, and no more than 72 UTF-8 bytes |
| Account ID | Canonical lowercase UUID format |
| Amount | Greater than zero, with at most two decimal places in prompted input |
| Per-operation limit | Maximum amount of `100000.00` |

Password length in characters and UTF-8 bytes may differ for non-ASCII characters.

Type `cancel` at supported prompts to stop the current operation. Menus use their displayed numbered options instead.

Passwords are masked while you type, so nothing appears on screen. In some IDE consoles masked input does not work. Run the app from PowerShell or Windows Terminal.

## Project Structure

```text
python-banking-system/
├── README.md
└── banking app/
    ├── main.py
    ├── bank.py
    ├── database.py
    ├── validators.py
    ├── banking_app.sql
    ├── requirements.txt
    └── .env.example
```

| File | Responsibility |
|---|---|
| `main.py` | Menus, registration, login, and user interaction |
| `bank.py` | Account classes, input helpers, and password handling |
| `database.py` | Database connections, queries, and transactions |
| `validators.py` | Validation for amounts, balances, names, IDs, and passwords |
| `banking_app.sql` | Initial database schema |
| `requirements.txt` | External Python dependencies |
| `.env.example` | Database configuration template |

The local `.env` file and generated logs should remain outside version control.

## Database Design

### `accounts`

Stores account information and the current balance.

| Column | Purpose |
|---|---|
| `account_id` | UUID account identifier and primary key |
| `owner` | Account holder's name |
| `balance` | Balance stored as `DECIMAL(12,2)` |
| `password_hash` | bcrypt password hash |
| `created_at` | Account creation timestamp |

### `transactions`

Stores deposits, withdrawals, and transfers.

| Column | Purpose |
|---|---|
| `transaction_id` | Auto-incrementing primary key |
| `transaction_type` | Deposit, withdrawal, or transfer |
| `amount` | Transaction amount |
| `account_id` | Account used for deposits or withdrawals |
| `sender_id` | Sending account for transfers |
| `receiver_id` | Receiving account for transfers |
| `time_of_transaction` | Transaction timestamp |

Deposits and withdrawals use `account_id`. Transfers use `sender_id` and `receiver_id`.

Foreign keys connect transaction records to accounts, while check constraints enforce balance, amount, and transaction-structure rules.

## Implementation Highlights

### Monetary values

The application uses Python's `Decimal` rather than binary floating-point values for monetary calculations.

### Password handling

Passwords are hashed with bcrypt before storage. Login verification compares the entered password against the stored hash, and password entry is masked.

### SQL queries

User-supplied values are passed through query parameters rather than inserted directly into SQL strings.

### Database transactions

Balance updates and their history entries share a commit/rollback boundary. Transfers group the sender debit, recipient credit, and history entry into one database transaction.

### Concurrent operations

Withdrawals check available funds in the update statement. Transfers lock the participating accounts in a consistent order before modifying balances.

## Known Limitations

- This is an educational simulation, not production banking software.
- The login attempt counter resets when a new login flow begins; it is not persistent account lockout.
- Balance displays use a cached value and may not immediately reflect incoming transfers from another session.
- Names are restricted to two ASCII alphabetic words.
- Login entry currently applies the same password rules as registration.
- Password reset, account recovery, and multifactor authentication are not implemented.
- The interface is command-line only.

## What I Learned

This project helped me practice:

- Building an interactive command-line application.
- Organizing code across multiple Python modules.
- Creating classes and validating object state.
- Designing relational tables and constraints.
- Using parameterized SQL queries.
- Managing commits, rollbacks, and account row locks.
- Hashing and verifying passwords.
- Handling invalid input and cancellation.
- Separating local credentials from source code.
- Documenting installation steps and project limitations.
