from src.exception import MaxDepositException
from src.exception import MinDepositException
from colorama import Style,Fore

from src.checkAuth import checkAuth
from src.db import dbConnection
from src.transaction import recordTransaction
from src.utilities import clearScreen

import mysql.connector

MAX_DEPOSIT_LIMIT = 100000.00
MIN_DEPOSIT_LIMIT = 500.00

def DepositMoney():
    try:
        accountNo = checkAuth()
        if accountNo:
            while True:
                amount = float(input("\nEnter amount: "))
                if amount <= 0:
                    print(Fore.RED+"\nAmount must be greater than zero.\n"+Style.RESET_ALL)
                    continue
                if deposit(amount, accountNo):
                    break
        else:
            print(Fore.RED + "Authentication failed!" + Style.RESET_ALL)
            return
    except ValueError:
        print("Please enter a valid number.")

    except Exception as e:
        print(f"\nError Message: {e}")

def deposit(amount, account_no):
    if amount < MIN_DEPOSIT_LIMIT:
        raise MinDepositException(amount)
    if amount > MAX_DEPOSIT_LIMIT:
        raise MaxDepositException(amount)
    conn = dbConnection()
    if conn is None:
        print("Failed to connect to database.")
        return

    cursor = None
    try:
        cursor = conn.cursor()
        query = "SELECT balance FROM account WHERE account_id = %s"
        cursor.execute(query, (account_no,))
        balance_result = cursor.fetchone()

        if balance_result is None:
            print("Account not found.")
            return

        balance = float(balance_result[0])

        new_balance = balance + amount

        balance_update_query = "UPDATE account SET balance = %s WHERE account_id = %s"
        cursor.execute(
            balance_update_query,
            (new_balance, account_no)
        )

        conn.commit()
        if recordTransaction(account_no, "deposit",amount):
            print("\n=============================")
            print(Fore.GREEN+"     Deposit Successful!"+Style.RESET_ALL)
            print("=============================")
            print(f"Previous Balance : {balance:.2f}")
            print(f"Deposited Amount : {amount:.2f}")
            print(f"New Balance      : {new_balance:.2f}")
            print("=============================\n")

            input("Press enter to continue...")
            clearScreen()
            return  True
        else:
            print("Deposit completed, but transaction recording failed.")

    except (MaxDepositException,MinDepositException) as e:
        print(f"Database Error: {e}")

    except mysql.connector.Error as e:
        print(f"Database Error: {e}")

    except Exception as e:
        print(f"Error: {e}")

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()