from src.db import dbConnection
from src.checkAuth import checkAuth
from src.utilities import clearScreen

import mysql.connector


def recordTransaction(
    account_no: int,
    transaction_type: str,
    transaction_amount: float
) -> bool:

    conn = dbConnection()

    if conn is None:
        print("Failed to connect to database")
        return False

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            INSERT INTO transaction
            (account_id, transaction_type, transaction_amount)
            VALUES (%s, %s, %s)
        """

        cursor.execute(
            query,
            (account_no, transaction_type, transaction_amount)
        )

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


def printTransactionHistory():

    try:
        accountNo = checkAuth()

        if accountNo:
            printHistory(accountNo)

        else:
            print("\nAuthentication failed!\n")

    except Exception as e:
        print(f"\nError Message: {e}")


def printHistory(accountNo):

    conn = dbConnection()

    if conn is None:
        print("Failed to connect to database")
        return False

    cursor = None

    try:
        cursor = conn.cursor()

        query = """
            SELECT
                transaction_id,
                account_id,
                transaction_type,
                transaction_amount,
                transaction_date
            FROM transaction
            WHERE account_id = %s
            ORDER BY transaction_date DESC
        """

        cursor.execute(query, (accountNo,))
        results = cursor.fetchall()

        if not results:

            print("\n*** No transaction history found ***\n")

        else:
            print("\n")
            print("=" * 72)
            print("                    Transaction Ledger")
            print("=" * 72)

            print(
                f"{'TID':<5}"
                f"{'Account No':<15}"
                f"{'Type':<15}"
                f"{'Amount':<15}"
                f"{'Date':<20}"
            )

            print("-" * 72)

            for transaction in results:
                transaction_id = transaction[0]
                account_id = transaction[1]
                transaction_type = transaction[2]
                transaction_amount = transaction[3]
                transaction_date = transaction[4]

                print(
                    f"{transaction_id:<5}"
                    f"{account_id:<15}"
                    f"{transaction_type:<15}"
                    f"{transaction_amount:<15.2f}"
                    f"{str(transaction_date):<20}"
                )

            print("=" * 72)

        input("\nPress Enter to exit...")
        clearScreen()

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