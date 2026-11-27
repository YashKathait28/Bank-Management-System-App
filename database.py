import sqlite3 

connection = sqlite3.connect("bank.db", check_same_thread=False)
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON")

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS accounts(
        name TEXT NOT NULL,
        account_num INTEGER PRIMARY KEY,
        balance INTEGER DEFAULT 0
    ) """

)

connection.commit()

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS transactions(
        id INTEGER PRIMARY KEY,
        account_num INTEGER NOT NULL,
        type TEXT NOT NULL,
        amount INTEGER NOT NULL,
        FOREIGN KEY (account_num) REFERENCES accounts(account_num)
    )
"""
)

connection.commit()

def create_accounts(name, account_num):
    if get_account(account_num) is not None:
        return "Account already exists!"
    cursor.execute(
        "INSERT INTO accounts (name, account_num) VALUES (?, ?)",
        (name, account_num)
    )
    connection.commit()

def get_account(account_num):
    cursor.execute(
        "SELECT * FROM accounts WHERE account_num = ?",
        (account_num,)
    )
    return cursor.fetchone()

def deposit_amount(amount, account_num):
    account = get_account(account_num)
    if account is None:
        return "Account not found!"
    if amount <=0:
        return "Invalid amount"
    try:
        cursor.execute(
            "UPDATE accounts SET balance = balance + ? WHERE account_num = ?",
            (amount, account_num)
        )

        cursor.execute(
            "INSERT INTO transactions (account_num, type, amount) VALUES (?, ?, ?)",
            (account_num, "Deposit", amount)
        )
        connection.commit()
        return "Deposit Successfull!" 
    except sqlite3.Error:
        connection.rollback()
        return "Deposit Failed!"

def withdraw_amount(amount, account_num):
    account = get_account(account_num)
    if account is None:
        return "Account not found!"
    if amount <=0:
        return "Invalid amount"
    if amount > account[2]:
        return "Insufficient Balance"
    try:
        cursor.execute(
            "UPDATE accounts SET balance = balance - ? WHERE account_num = ?",
            (amount, account_num)
        )

        cursor.execute(
            "INSERT INTO transactions (account_num, type, amount) VALUES (?, ?, ?)",
            (account_num, "Withdrawal", amount)
        )
        connection.commit()
        return "Withdrawal Successfull!" 
    except sqlite3.Error:
        connection.rollback()
        return "Withdrawal Failed!"

def get_transactions(account_num):
    account = get_account(account_num)
    if account is None:
        return "Account not found!"
    cursor.execute(
        "SELECT * FROM transactions WHERE account_num = ?",
        (account_num,)
    )
    return cursor.fetchall()

def delete_account(account_num):
    account = get_account(account_num)
    if account is None:
        return "Account not found!"
    try:
        cursor.execute(
                "DELETE FROM transactions WHERE account_num = ?",
                (account_num,)
            )
        cursor.execute(
            "DELETE FROM accounts WHERE account_num = ?",
            (account_num,)
        )
        connection.commit()
        return ("Delete Operation Successfully!")
    except sqlite3.Error:
        connection.rollback()
        return ("Delete Operation Failed!")  

# if __name__ == "__main__":
#     create_accounts("Rakesh", 11111)
#     print(get_account(11111))
#     print(deposit_amount(5000, 11111))
#     print(get_account(11111))
#     print(withdraw_amount(2000, 11111))
#     print(get_account(11111))
#     print(get_transactions(11111))
#     print(delete_account(11111))
#     print(get_account(11111))