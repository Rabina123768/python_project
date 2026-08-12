from src.db import dbConnection
from colorama import Fore,Style
import random
import os

import time
import subprocess
import mysql.connector

def createPin(accNo)->int:
     pin = random.randint(1000,9999)
     conn = dbConnection()
     if conn is None:
          print("Failed to connect database")
          return
     cursor = None
     try:
          cursor = conn.cursor()
          query = "INSERT INTO auth (account_id,pin) values (%s,%s)"
          authDetail = (accNo,pin)
          cursor.execute(query,authDetail)
          conn.commit()
          return pin
     except mysql.connector.Error as e:
          return f"Database error occured: {e}"
     finally:
          if cursor is not None:
              cursor.close()
          if conn is not None:
            conn.close()

def checkExistingPhoneNumber(contact):
     conn = dbConnection()
     if conn is None:
          print("Failed to connect database")
          return
     cursor = None
     try:
          cursor = conn.cursor()
          query = "SELECT contact FROM account WHERE contact = %s"
          cursor.execute(query,(contact,))
          result = cursor.fetchone()
          if result is not None:
              # phone already exxist
              return True
          else:
              return False
     except mysql.connector.Error as e:
          return f"Database error occured: {e}"
     finally:
          if cursor is not None:
              cursor.close()
          if conn is not None:
            conn.close()

def verifyPin(enteredAccountNumber: int, enteredPin: int) -> bool:
    conn = dbConnection()
    if conn is None:
        print("Failed to connect database")
        return False
    cursor = None
    try:
        cursor = conn.cursor()
        query = "SELECT account_id FROM auth WHERE account_id = %s AND pin = %s"
        credentials = (enteredAccountNumber, enteredPin)
        cursor.execute(query, credentials)
        result = cursor.fetchone()
        if result is not None:
            return True
        else:
            return False
    except mysql.connector.Error as e:
        print(f"Database verification error occurred: {e}")
        return False
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None:
            conn.close()

def checkAccount(accountNo: int) -> bool:
    conn = dbConnection()
    if conn is None:
        print("Failed to connect to database")
        return False

    cursor = None
    try:
        cursor = conn.cursor()
        query = "SELECT account_id FROM account WHERE account_id = %s"
        cursor.execute(query, (accountNo,))
        result = cursor.fetchone()

        if result is not None:
            return True
        else:
            return False

    except mysql.connector.Error as e:
        print(f"Database account not found error: {e}")
        return False # 5. Explicitly return False on error
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None:
            conn.close()

def clearScreen():
    command = 'cls' if os.name == 'nt' else 'clear'
    subprocess.run(command, shell=True)



def waitTimer(seconds=30):
    if seconds == 10:
        print(Fore.RED+"\nToo many failed attempts.")
        print("Please wait...\n")

    for remaining in range(seconds, 0, -1):
        print(f"Retry in {remaining:02d} seconds", end="\r")
        time.sleep(1)

    print(" " * 30, end="\r")
    print(Style.RESET_ALL+"You can try again now.")