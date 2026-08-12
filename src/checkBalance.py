from src.db import dbConnection
from src.checkAuth import checkAuth
from src.utilities import clearScreen
from colorama import Fore,Style
from src.transaction import recordTransaction
import mysql.connector

def checkBalance():
    try:
        accountNo = checkAuth()

        if accountNo:
            balance(accountNo)
        else:
            print(Fore.RED + "Authentication failed!" + Style.RESET_ALL)
            return

    except Exception as e:
        print(f"\nError Message: {e}")

def balance(accountNo):
    conn = dbConnection()

    if conn is None:
        print("Failed to connect to database")
        return False

    cursor = None

    try:
        cursor = conn.cursor()
        query = "SELECT balance FROM account WHERE account_id = %s"
        cursor.execute(query, (accountNo,))
        result = cursor.fetchone()

        balance = result[0]

        if result is None:
            print("Failed to check balance")
        else:
            recordTransaction(accountNo,"view balance",balance)
            print("\n==========================")
            print(f"Your Balance: {balance}")
            print("==========================\n")
            input("Press enter to continue...")
            clearScreen()

    except mysql.connector.Error as e:
        print(f"Database Error: {e}")

    except Exception as e:
        print(f"Error: {e}")

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()