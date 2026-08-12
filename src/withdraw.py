from src.checkAuth import checkAuth
from src.transaction import recordTransaction
from src.utilities import clearScreen
from colorama import Style,Fore
from src.exception import InsufficientBalanceException,MaxWithdrawException,MinWithdrawException

from src.db import dbConnection
import mysql.connector

MAX_WITHDRAW_LIMIT = 100000.00
MIN_WITHDRAW_LIMIT = 500.00

def withDrawMoney():
    global MAX_WITHDRAW_LIMIT,MIN_WITHDRAW_LIMIT
    try:
        accountNo = checkAuth()
        if accountNo:
            while True:
                try:
                    amount = float(input("\nEnter amount: "))
                    if amount > MAX_WITHDRAW_LIMIT:
                            raise MaxWithdrawException()
                    if amount < MIN_WITHDRAW_LIMIT:
                            raise MinWithdrawException()
                    if amount <= 0:
                        print(Fore.RED+"\nAmount must be greater than zero.\n"+Style.RESET_ALL)
                        continue
                    if withdraw(amount, accountNo):
                        break
                except (MinWithdrawException,MaxWithdrawException) as e:
                         print(Fore.RED+f"\n{e}"+Style.RESET_ALL)
        else:
            print(Fore.RED + "Authentication failed!" + Style.RESET_ALL)
            return
    except Exception as e:
         print(f"\nError Message: {e}")

def withdraw(amount,accountNo):
    conn = dbConnection()
    if conn is None:
        print("Faild to connect database: ")
        return
    cursor = None

    try:
        cursor = conn.cursor()
        query = "SELECT balance FROM account WHERE account_id = %s"
        cursor.execute(query, (accountNo,))
        balance_result = cursor.fetchone()

        if balance_result is None:
            print("Account not found.")
            return False

        balance = float(balance_result[0])

        if balance < amount:
             raise InsufficientBalanceException(amount)

        new_balance = balance-amount

        balance_update_query = "UPDATE account SET balance = %s WHERE account_id = %s"
        cursor.execute(balance_update_query,(new_balance, accountNo))

        conn.commit()
        if recordTransaction(accountNo, "withdraw",amount):
            print("\n=============================")
            print(Fore.GREEN+"     Withdraw Successful!"+Style.RESET_ALL)
            print("=============================")
            print(f"Previous Balance : {balance:.2f}")
            print(f"Withdraw Amount : {amount:.2f}")
            print(f"New Balance      : {new_balance:.2f}")
            print("=============================\n")

            input("Press enter to continue ....")
            clearScreen()
            return True
        else:
            print("Withdraw completed, but transaction recording failed.")
            return False
    except InsufficientBalanceException as e:
             print(f"\nError Message: {e}")
    except Exception as e:
             print(f"\nError Message: {e}")
