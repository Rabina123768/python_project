from src.checkAuth import checkAuth
from src.db import dbConnection
from src.transaction import recordTransaction
from src.utilities import checkAccount
from src.utilities import clearScreen
from colorama import Fore,Style

from src.exception import MaxTransferException,MinTransferException

import mysql.connector

MAX_TRANSFER_LIMIT = 100000
MIN_TRANSFER_LIMIT = 500

def transferMoney():

    try:
        accountNo = checkAuth()
        if not accountNo:
            print("Authentication failed.")
            return
        while True:
            try:
                transferAccountNumber = int( input("\nEnter transfer account No: "))
                if not checkAccount(transferAccountNumber):
                    print(Fore.RED+"\nAccount does not exist!.Try again"+Style.RESET_ALL)
                    continue
                if transferAccountNumber == accountNo:
                    print(Fore.RED+"You cannot transfer money to your own account!"+Style.RESET_ALL)
                    continue

                amount = float(input("Enter amount: "))
                if amount <= 0:
                    print(Fore.RED+"Amount should be greater than zero."+Style.RESET_ALL)
                    continue

                if amount < MIN_TRANSFER_LIMIT:
                    raise MinTransferException()
                if amount > MAX_TRANSFER_LIMIT:
                    raise MaxTransferException()
                # Check receiver account
                
                if transfer(accountNo,transferAccountNumber,amount):
                    print("\n")
                    print("="*33)
                    print(Fore.GREEN+"      Transfer Successful"+Style.RESET_ALL)
                    print("="*33)
                    input("\nPress enter to continue...")
                    clearScreen()

                    break
                else:
                    print("Failed to transfer money!")
            except (MaxTransferException,MinTransferException) as e:
                print(f"\n{e}")
            except Exception as e:
                print(f"Error: {e}")
    except Exception as e:
        print(f"{e}")

def transfer(userAccountNo,transferAccountNo,amount):
    conn = dbConnection()
    if conn is None:
        print("Database connection failed.")
        return False
    cursor = None
    try:
        cursor = conn.cursor()
        # Get sender balance
        query = "SELECT balance FROM account WHERE account_id = %s"
        cursor.execute(query,(userAccountNo,))
        sender_result = cursor.fetchone()
        sender_balance = float(sender_result[0])
        # Check sufficient balance
        if sender_balance < amount:
            print(Fore.RED+"Insufficient balance."+Style.RESET_ALL)
            return False

        # Check receiver account
        query = "SELECT balance FROM account WHERE account_id = %s"
        cursor.execute(query,(transferAccountNo,))
        receiver_result = cursor.fetchone()
        receiver_balance = float(
            receiver_result[0]
        )

        # Calculate new balances
        new_sender_balance = sender_balance - amount
        new_receiver_balance = receiver_balance + amount

        # Update sender
        update_sender = "UPDATE account SET balance = %s WHERE account_id = %s"

        cursor.execute(update_sender,(new_sender_balance,userAccountNo))

        # Update receiver
        update_receiver = "UPDATE account SET balance = %s WHERE account_id = %s"

        cursor.execute(update_receiver,(new_receiver_balance,transferAccountNo))

        # Commit account balance changes
        conn.commit()

        # Record sender transaction
        ownRec = recordTransaction(userAccountNo,"debit",amount)

        # Record receiver transaction
        transRec = recordTransaction(transferAccountNo,"credit",amount)

        if not ownRec:
            print("Money transferred, but failed to record ""sender transaction.")

        if not transRec:
            print("Money transferred, but failed to record ""receiver transaction.")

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