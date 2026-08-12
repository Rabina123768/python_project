from src.account import createAccount
from src.view import viewDetail
from src.deposit import DepositMoney
from src.exception import WrongChoiceException
from src.withdraw import withDrawMoney
from src.utilities import clearScreen
from src.checkBalance import checkBalance
from src.changePin import changePin
from src.transaction import printTransactionHistory
from src.transfer import transferMoney

from colorama import Style,Fore

def showMenu():
    while True:
        print("========= Option List ========")
        print("[1] Create Account")
        print("[2] View Details")
        print("[3] Deposit Money")
        print("[4] Withdraw Money")
        print("[5] Transfer Money")
        print("[6] Check Balance")
        print("[7] Change Pin")
        print("[8] Print Transaction History")
        print("[0] Exit ")
        print("=============================")

        try:
            choiceList = ["0", "1", "2", "3", "4", "5", "6","7","8"]
            user_input = input("Enter your choice: ")

            if user_input == "":
                return

            if user_input not in choiceList:
                raise WrongChoiceException(user_input)
            else:
                choice = int(user_input)
                if choice != 0:
                    clearScreen()

        except WrongChoiceException as e:
            print(Fore.RED+f"\nError Message: {e}\n"+Style.RESET_ALL)
            input("")
            clearScreen()
            continue

        except Exception as e:
            print(f"Error Message: \n{e}")
            print(f"Error type: {type(e).__name__}")
            continue

        if choice == 1:
            print("\nNew User Account account")
            print("----------------------------")
            createAccount()

        elif choice == 2:
            print("\nView your account details")
            print("---------------------------")
            viewDetail()

        elif choice == 3:
            print("\nDeposit Money")
            print("----------------")
            DepositMoney()

        elif choice == 4:
            print("\nWithdraw Money")
            print("----------------")
            withDrawMoney()

        elif choice == 5:
            print("\nTransfer Money")
            print("----------------")
            transferMoney()

        elif choice == 6:
            print("\nCheck Your Balance")
            print("--------------------")
            checkBalance()


        elif choice == 7:
            print("\nChange Pin Number")
            print("-------------------")
            changePin()

        elif choice == 8:
            print("\nPrint Transaction History")
            print("---------------------------")
            printTransactionHistory()

        elif choice == 0:
            print(Fore.CYAN+"\nThank you. Goodbye!"+Style.RESET_ALL)
            break
