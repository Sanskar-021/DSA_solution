listed_accounts ={}
saved_accounts = set()
WIDTH = 44

def header(title):
    print("\n+" + "=" * WIDTH + "+")
    print("|" + title.center(WIDTH) + "|")
    print("+" + "=" * WIDTH + "+")

def option(text):
    print("|   " + text.ljust(WIDTH - 3) + "|")

def footer():
    print("+" + "-" * WIDTH + "+")

def success(message):
    print("\n  [OK] " + message)

def error(message):
    print("\n  [!!] " + message)

def save_account(acct_num):
    with open("accounts.txt","a") as file:
        file.write(acct_num + "\n")
        saved_accounts.add(acct_num)

def load_accounts():
    file = open("accounts.txt", "r")#

    for line in file:
        acct_num = line.strip()

        if acct_num:
            saved_accounts.add(acct_num)
    file.close()


def create_account():
    cust_name =input("Enter your name: ")
    acct_num =input("Enter account number: ")

    if acct_num in listed_accounts:
            print("Account already exist")
            return
    elif not acct_num.isdigit():
            print("Invalid Account No")
            return
           
    pin =input("Enter four digit PIN:")
    if (len(pin)!= 4 or not pin.isdigit()):
        print("Invalid PIN")
        return

    listed_accounts[acct_num] = {
        "name":cust_name,
        "pin":pin,
        "balance":0,
        "history":[]
    }

    save_account(acct_num)
    print("Account created successfully")

def main_menu():
    while True:
        header("\n==== WELCOME TO OUR MINI BANKING SYSTEM ====")
        print("\n1. => Create Account")
        print("2. => Login")
        print("3. => Exit")
        footer()

        choice =input("Enter your choice: ")
        if choice =="1": 
            create_account()
        elif choice =="2":
            login()
        elif choice =="3":
            header("Thank you for using our MINI BANKING SYSTEM")
            break
        else:
            print("Invalid choice , please try again.")

def banking_menu(acct_num):     
     while True:
        header("\n=== Banking Menu ===")
        print("1. Deposit money")
        print("2. Withdraw money")
        print("3. Check balance")
        print("4. Transaction history")
        print("5. Logout")
        footer()

        choice = input("Enter your choice: ")

        if choice == "1":
             amount=float(input("Enter amount to deposit:"))
             if amount <= 0:
                print("Invalid amount.Please enter a positive value.")
             else:
                 listed_accounts[acct_num]["balance"] += amount
                 listed_accounts[acct_num]["history"].append(f"Deposited: {amount}")
                 print(f"Successfully deposited {amount}. New balance: {listed_accounts[acct_num]['balance']}")

        elif choice == "2":
             amount=float(input("Enter amount to withdraw:"))
             if amount <= 0:
                 print("Invalid amount. Please enter a positive value.")
             elif amount > listed_accounts[acct_num]["balance"]:
                 print("Insufficient balance.")
             else:
                 listed_accounts[acct_num]["balance"] -= amount
                 listed_accounts[acct_num]["history"].append(f"Withdrew: {amount}")
                 print(f"Successfully withdrew {amount}.\n New balance: {listed_accounts[acct_num]['balance']}")

        elif choice == "3":
             header("ACCOUNT BALANCE")
             option(f"Current balance: {listed_accounts[acct_num]['balance']}")
             footer()

        elif choice == "4":
             header("Transaction history:")
             for transaction in listed_accounts[acct_num]["history"]:
                 print(transaction)
                 footer()

        elif choice == "5":
                print("Logging out")
                break        
        else:
             print("Invalid choice. Please try again.")

def login():
    header("SECURE LOGIN")
    acct_num = input("Enter account number: ")

    if acct_num not in listed_accounts:
        print("Account does not exist!")
        return

    pin = input("Enter your PIN: ")
    if pin == listed_accounts[acct_num]["pin"]:
        print("Login Successful")
        print("Welcome", listed_accounts[acct_num]["name"])
        banking_menu(acct_num)
    else:
        print("Incorrect PIN")
load_accounts()
main_menu()