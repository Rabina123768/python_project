from src.checkAuth import checkAuth
from src.db import dbConnection
from src.utilities import clearScreen
from colorama import Fore,Style
import mysql.connector


def changePin():
    try:
        accountNo = checkAuth()

        if accountNo:
            while True:
                new_pin = int(input("\nEnter new pin: "))
                re_pin = int(input("Re-enter new pin: "))

                if new_pin != re_pin:
                    print(Fore.RED+"\nPIN does not match!\n",Style.RESET_ALL)
                    continue

                if pinChange(accountNo, new_pin):
                    print("\n==========================")
                    print(Fore.GREEN+"PIN changed successfully!"+Style.RESET_ALL)
                    print("==========================\n")
                    input("Press enter to continue...")
                    clearScreen()
                    break

                else:
                    print(Fore.RED+"\nFailed to change PIN.\n"+Style.RESET_ALL)

        else:
            print("\nAuthentication failed!\n")

    except ValueError:
        print("\nPlease enter numbers only.\n")

    except Exception as e:
        print(f"\nError Message: {e}")
        print(f"Error type: {type(e).__name__}\n")


def pinChange(account_no: int, new_pin: int) -> bool:
    conn = dbConnection()

    if conn is None:
        print("Failed to connect to database")
        return False
    cursor = None

    try:
        cursor = conn.cursor()

        query = "UPDATE auth SET pin = %s WHERE account_id = %s"
        cursor.execute(query, (new_pin, account_no))

        if cursor.rowcount == 0:
            print("Account PIN was not updated.")
            return False

        conn.commit()
        return True

    except mysql.connector.Error as e:
        print(f"Database Error: {e}")
        return False

    except Exception as e:
        print(f"Error: {e}")
        return False

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()