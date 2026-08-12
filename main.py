from src.utilities import clearScreen
from src.menu import showMenu
from colorama import Style,Fore
clearScreen()
print(Fore.CYAN+"\n------------------------------")
print("    Bank Management System")
print("------------------------------\n"+Style.RESET_ALL)
showMenu()