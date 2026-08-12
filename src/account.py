from src.db import dbConnection
from src.utilities import createPin, checkExistingPhoneNumber
from src.utilities import clearScreen

import random
import mysql.connector

def createAccount():
    # Generates the random 6-digit identification integer
    accountNo = random.randint(100000, 999999)

    firstName = input("Enter first name: ").strip()
    lastName = input("Enter last name: ").strip()
    age_input = input("Enter age: ").strip()
    contact = input("Enter contact: ").strip()
    address = input("Enter address: ").strip()

    if not firstName or not lastName or not age_input or not contact or not address:
         print("!!! All details must be filled !!!")
         return

    try:
         age = int(age_input)
    except ValueError:
         print("!!! Age must be a valid whole number !!!")
         return

    if checkExistingPhoneNumber(contact):
         print("*******************************************************")
         print(f"!!! Phone no already exist. One number one account !!!")
         print("*******************************************************")

         return

    is_saved = addNewAccount(accountNo, firstName, lastName, age, contact, address)

    if is_saved:
         pinResult = createPin(accountNo)
         print("\n============================")
         print("Account created sucesssfully")
         print("============================")
         print(f"Name: {firstName.capitalize()} {lastName.capitalize()}")
         print(f"Account Number: {accountNo}")
         print(f"Pin: {pinResult}")
         print("============================")

         print("Change your pin.")
         print("Keep your credential secure")
         print("----------------------------\n")
         input("press enter to continue....")
         clearScreen()


    else:
         print("!!! Failed to finalize banking account setup due to system error !!!")


def addNewAccount(accNo, firstName, lastName, age, contact, address):
        conn = dbConnection()
        if conn is None:
            print("Failed to connect database")
            return False

        cursor = None
        try:
            cursor = conn.cursor(buffered=True)
            query = """
                INSERT INTO account (account_id, first_name, last_name, age, contact, address) 
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            accountDetail = (accNo, firstName, lastName, age, contact, address)
            cursor.execute(query, accountDetail)
            conn.commit()
            return True 

        except mysql.connector.Error as e:
             if conn:
                  conn.rollback()
             print(f"Database insertion failed: {e}")
             return False

        finally:
             if cursor is not None:
                  cursor.close()
             if conn is not None:
                  conn.close()
