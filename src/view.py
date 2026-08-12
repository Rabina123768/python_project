from src.checkAuth import checkAuth
from src.utilities import clearScreen
from src.db import dbConnection
import mysql.connector

def viewDetail():
    try:
        accountNo = checkAuth()
        if accountNo:
            showAccountDetail(accountNo)
        else:
            return
    except ValueError:
        print("\n!!! Error: Account number and PIN must be numeric numbers !!!")

def showAccountDetail(accountNo):
    conn = dbConnection()
    if conn is None:
        print("Failed to connect database")
        return
        
    cursor = None
    try:
        cursor = conn.cursor()
        query = "SELECT account_id, first_name, last_name, age, contact, address, balance, created_at FROM account WHERE account_id = %s"
        cursor.execute(query, (accountNo,))
        result = cursor.fetchone()

        if result is None:
            print("Failed to fetch account detail")
        else:
            accountNo, first_name, last_name, age, contact, address, balance,created_at = result

            print("\n========================================")
            print(f"Account Number: {accountNo}")
            print(f"Name: {first_name.capitalize()} {last_name.capitalize()}")
            print(f"Age: {age}")
            print(f"Contact: {contact}")
            print(f"Address: {address.capitalize()}")
            print(f"Balance: Rs. {balance:,.2f}")
            print(f"Account Created: {created_at}")
            print("========================================\n")
            input("Press enter to exit ...")
            clearScreen()

    except mysql.connector.Error as e:
        print(f"Failed to fetch data from database: {e}")
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None:
            conn.close()

