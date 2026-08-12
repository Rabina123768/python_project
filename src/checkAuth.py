from src.db import dbConnection
from src.utilities import waitTimer
from src.utilities import clearScreen
import mysql.connector
from colorama import Fore,Style

def checkAuth():
    while True:
        account_number = int(input("Enter your Account Number: "))

        conn = dbConnection()

        if conn is None:
            print("Failed to connect to database.")
            return None

        cursor = None

        try:
            cursor = conn.cursor()

            query = """
                SELECT a.account_id, au.pin
                FROM account a
                JOIN auth au ON a.account_id = au.account_id
                WHERE a.account_id = %s
            """

            cursor.execute(query, (account_number,))
            result = cursor.fetchone()

            if result is None:
                print(Fore.RED+"\nAccount not found! Please enter a valid account number.\n"+Style.RESET_ALL)
                continue

            db_pin = int(result[1])

            attempts = 0

            while attempts < 3:
                pin = int(input("Enter PIN: "))

                if pin == db_pin:
                    return account_number
                if attempts == 1:
                    waitTimer(10)

                attempts += 1
                remaining = 3 - attempts

                if remaining > 0:
                    print(Fore.RED+f"\nIncorrect PIN! {remaining} attempt remaining.\n",Style.RESET_ALL)

            clearScreen()
            return None

        except mysql.connector.Error as e:
            print(f"Database error during authentication: {e}")
            return None

        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            return None

        finally:
            if cursor:
                cursor.close()

            if conn:
                conn.close()