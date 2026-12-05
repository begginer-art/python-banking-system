import mysql.connector
import os
from dotenv import load_dotenv
from validators import validate_amount, validate_id

load_dotenv()


def get_connection():
    required_vars = ["DB_HOST", "DB_USER", "DB_PASSWORD", "DB_NAME"]
    missing = [var for var in required_vars if not os.getenv(var)]
    if missing:
        raise RuntimeError(
            f"Missing database environment variables: {','.join(missing)}"
        )

    return mysql.connector.connect(
        user=os.getenv("DB_USER"),
        host=os.getenv("DB_HOST"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
    )


def save_account(account_id, owner, account_pass):
    connection = get_connection()
    cursor = None
    sql = """
        insert into accounts(account_id,owner,password_hash) values(%s,%s,%s)
    """
    try:
        cursor = connection.cursor()
        cursor.execute(sql, (account_id, owner.strip(), account_pass))
        connection.commit()
    except Exception as e:
        connection.rollback()
        raise
    finally:
        try:
            if cursor is not None:
                cursor.close()
        finally:
            connection.close()


def get_account(account_id):
    account_id = validate_id(account_id)
    connection = get_connection()
    cursor = None
    sql = """
        select owner,account_id,balance,password_hash
        from accounts
        where account_id = %s
        """
    try:
        cursor = connection.cursor()
        cursor.execute(sql, (account_id,))
        rows = cursor.fetchone()
        if rows is None:
            raise LookupError("Account not found")
        return rows
    finally:
        try:
            if cursor is not None:
                cursor.close()
        finally:
            connection.close()


def update_balance(account_id, amount, operation):
    account_id = validate_id(account_id)
    amount = validate_amount(amount)
    cursor = None
    if operation == "deposit":
        sql = """
            update accounts
            set balance = balance + %s
            where account_id = %s
            """
        sql_insert = """
            insert into transactions(transaction_type,amount,account_id)
            values('deposit',%s,%s)
                    """
    elif operation == "withdraw":
        sql = """
                update accounts
                set balance = balance - %s
                where account_id = %s and balance >= %s
               """
        sql_insert = """
             insert into transactions(transaction_type,amount,account_id)
            values('withdraw',%s,%s)
                """
    else:
        raise ValueError("Please enter valid operation!!")
    connection = get_connection()

    try:
        cursor = connection.cursor()
        if operation == "withdraw":
            cursor.execute(
                sql,
                (
                    amount,
                    account_id,
                    amount,
                ),
            )
        elif operation == "deposit":
            cursor.execute(
                sql,
                (
                    amount,
                    account_id,
                ),
            )
        if cursor.rowcount == 0:
            cursor.execute(
                "select 1 from accounts where account_id = %s;", (account_id,)
            )
            if cursor.fetchone() is None:
                raise LookupError("Account not found ")
            raise ValueError("Insufficient funds!")
        if operation == "withdraw":
            cursor.execute(
                sql_insert,
                (
                    amount,
                    account_id,
                ),
            )
        elif operation == "deposit":
            cursor.execute(
                sql_insert,
                (
                    amount,
                    account_id,
                ),
            )
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        try:
            if cursor is not None:
                cursor.close()
        finally:
            connection.close()


def transfer_money(sender_id, receiver_id, amount):
    sender_id = validate_id(sender_id)
    receiver_id = validate_id(receiver_id)
    amount = validate_amount(amount)
    sql_sen = """
        update accounts
        set balance = balance -%s
        where account_id = %s and balance>= %s;
        """
    sql_rec = """
            update accounts
            set balance = balance +%s
            where account_id = %s;
        """
    sql_insert = """
        insert into transactions (transaction_type, amount,sender_id,receiver_id) 
        values('transfer', %s,%s,%s);
        """
    if sender_id == receiver_id:
        raise ValueError("Both the sender and receiver have the same account id!")

    connection = get_connection()
    cursor = None
    try:
        cursor = connection.cursor()
        for locked_id in sorted((sender_id, receiver_id)):
            cursor.execute(
                "select 1 from accounts where account_id = %s for update", (locked_id,)
            )
            if cursor.fetchone() is None:
                raise ValueError("Account not found!")
        cursor.execute(
            sql_sen,
            (
                amount,
                sender_id,
                amount,
            ),
        )
        if cursor.rowcount == 0:
            raise ValueError("Insufficient funds!")
        cursor.execute(
            sql_rec,
            (
                amount,
                receiver_id,
            ),
        )
        if cursor.rowcount == 0:
            raise ValueError("Account not found!")
        cursor.execute(
            sql_insert,
            (
                amount,
                sender_id,
                receiver_id,
            ),
        )
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        try:
            if cursor is not None:
                cursor.close()
        finally:
            connection.close()


def get_history(account_id):
    account_id = validate_id(account_id)
    sql = """
        select a.transaction_id,
        CASE
             when a.transaction_type = 'transfer' and a.sender_id = %s THEN 'transfer out'
             when a.transaction_type = 'transfer' and a.receiver_id = %s THEN 'transfer in'
             ELSE a.transaction_type
             END transaction_type,
        a.sender_id,
        a.receiver_id,
        a.amount,
        a.time_of_transaction,
        b.owner sender_name ,
        c.owner receiver_name
        from transactions a
        left join accounts b on a.sender_id = b.account_id
        left join accounts c on a.receiver_id = c.account_id
        where a.account_id = %s or a.sender_id = %s or a.receiver_id = %s
        order by a.time_of_transaction DESC;
        """
    connection = get_connection()
    cursor = None
    try:
        cursor = connection.cursor()
        cursor.execute(
            sql,
            (
                account_id,
                account_id,
                account_id,
                account_id,
                account_id,
            ),
        )
        rows = cursor.fetchall()
        return rows
    finally:
        try:
            if cursor is not None:
                cursor.close()
        finally:
            connection.close()
