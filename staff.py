import json
import random
import os

class Staff:
    def __init__(self):
        initial_dir = os.path.dirname(os.path.abspath(__file__))
        self.userFilepath = os.path.join(initial_dir,"userDb.json")
        self.staffFilepath = os.path.join(initial_dir,"staffDb.json")
        # self.userFilepath = "C:\\Users\\shalom\\Desktop\\HIIT_SIWES\\PYTHON\\PYTHONPROJECTS\\cmdBankProject\\userDB.json"
        #self.staffFilepath = "C:\\Users\\shalom\\Desktop\\HIIT_SIWES\\PYTHON\\PYTHONPROJECTS\\cmdBankProject\\staffDB.json"
    def createUser(self):#create user account function
        name = input("your name: ").strip()
        username = input("enter your username: ").strip()
        password = input("enter password: ").strip()
        password2 = input("enter password again: ").strip()
        pin = input("enter new pin: ").strip()
        pin2 = input("enter pin again: ").strip()
        initialDeposit = int(input("enter inital deposit: ").strip())
        status = "active"
        accountNumber = self.accountNoGenerator()

        customer = {
            "name": name,
            "username": username,
            "password": password2,
            "pin": pin2,
            "balance": initialDeposit,
            "status": status,
            "accountNumber" : accountNumber
        }
        
        if password == password2 and pin == pin2 and name != "" and username != "" and password != "" and pin != "" and initialDeposit > 0:
            with open(self.userFilepath, "r") as f:
                data = json.load(f) #loads the list db storing user objects 
                for user in data:
                    #while user["accountNumber"] == accountNumber:
                    if user["accountNumber"] == accountNumber:
                        print("account number generated already exists")
                        break
                    else:
                        customer["accountNumber"] = accountNumber
                        break
            data.append(customer)
            with open(self.userFilepath, 'w') as f:
                json.dump(data, f, indent=4)
            print("user account successfully created ✅")
        else:
            print("incorrect input. try again 😑")

    def deposit(self): #deposit for customer
        credentials = self.userAuthorazation()
        db = self.dbAPI()
        found = False
        for user in db:
            if user["username"] == credentials[0] and user["password"] == credentials[1]:
                amount = int(input("enter deposit amount: ").strip())
                oldBalance = user["balance"]
                newBalance = oldBalance + amount
                user["balance"] = newBalance
                with open(self.userFilepath, 'w') as f:
                    json.dump(db, f, indent=4)
                print(f"{user["name"]}, you have successfully deposited {amount}. \nyour new balance is {newBalance}")
                found = True
                break
        if not found:
            print("invalid authorization credentials 😑")

    def withdrawal(self):
        credentials = self.userAuthorazation()
        db = self.dbAPI()
        found = False
        for user in db:
            if user["username"] == credentials[0] and user["password"] == credentials[1] and user["status"] == "active":
                amount = int(input("amount: ").strip())
                if user["balance"] >= amount and amount > 0:
                    newbalance = user["balance"] - amount
                    user["balance"] = newbalance
                    with open(self.userFilepath, 'w') as f:
                        json.dump(db, f, indent=4)
                    print(f"{user["name"]}, you have successfully withdrawn {amount}. \nyour new balance is {newbalance}")
                found = True
                break
        if not found:
                print("incorrect credentials")
            
    def checkBalance(self):
        credentials = self.userAuthorazation()
        db = self.dbAPI()
        found = False
        for user in db:
            if user["username"] == credentials[0] and user["password"] == credentials[1]:
                print(f"{user["name"]}, your available balance is {user["balance"]}")
                found = True
                break
        if not found:
            print("invalid authorization credentials")
        
    def restrictAccount(self):
        credentials = self.userAuthorazation()
        db = self.dbAPI()
        found = False
        for user in db:
            if user["username"] == credentials[0] and user["password"] == credentials[1]:
                user["status"] = "deactivated"
                with open(self.userFilepath, 'w') as f:
                    json.dump(db, f, indent=4)
                print(f"{user["name"]} account has successfully been De-activated. 😊")
                found = True
                break
        if not found:
            print("could not find account associated with user login credentials 😩")

    def reactivateAccount(self):
        credentials = self.userAuthorazation()
        db = self.dbAPI()
        found = False
        for user in db:
            if user["username"] == credentials[0] and user["password"] == credentials[1]:
                user["status"] = "active"
                with open(self.userFilepath, 'w') as f:
                    json.dump(db, f, indent=4)
                print(f"{user["name"]} account has successfully been Re-activated.😎")
                found = True
                break
        if not found:
            print("could not find account associated with user login credentials😑")

    def userAuthorazation(self):# returns login data as a list
        username = input("enter username: ").strip()
        password = input("enter password: ").strip()
        loginData = [username, password]
        return loginData
    
    def accountNoGenerator(self):
        accountNumber = random.randint(2220000000, 2229999999)
        return accountNumber
    
    def dbAPI(self):
        with open(self.userFilepath, "r") as f:
            data = json.load(f) #loads the list db storing user objects
            return data
    def staffDBAPI(self):
        with open(self.staffFilepath, "r") as f:
            data = json.load(f) #loads the list db storing user objects
            return data  

    def validateStaff(self, username, password):
        db = self.staffDBAPI()
        found = False
        for user in db:
            if user["username"] == username and user["password"] == password:
                found = True
                print("login successfull.")
                self.run()
        if not found:
                        print("could not find account associated with user login credentials")   
    def viewAllCustormer(self):
        db = self.dbAPI()
        print("📜  CUSTOMER NAME  |  CUSTOMER BALANCE($)  |  CUSTOMER ACCOUNTNUMBER  | STATUS  ")
        counter = 1
        for user in db:
            print(f"{counter}. {user["name"]}   |   ${user["balance"]}   |   {user["accountNumber"]}  |   {user["status"]}\n")
            counter += 1

    def deleteUserAccount(self):
        credentials = self.userAuthorazation()
        db = self.dbAPI()
        usernameParm, passwordParm = credentials
        db = [
            d for d in db
            if not (d.get("username") == usernameParm and d.get("password") == passwordParm)
        ]
        with open(self.userFilepath, 'w') as f:
            json.dump(db, f, indent=4) 
            print(f"{usernameParm} account has successfully been deleted")

    def menu(self):
        print("please enter the following command below to proceed")
        print("- enter 'create' to create customer account")
        print("- enter 'view' to view all customers")
        print("- enter 'deposit' to deposit into customer account")
        print("- enter 'restrict' to deactivate customer account")
        print("- enter 're-activate' to re-activate customer account")
        print("- enter 'balance' to check customer account balance")
        print("- enter 'withdraw' to withdraw for customer")
        print("- enter 'delete' to delete customer account")
        print("- enter 'menu' for menu")
        print("- enter 'exit' to log out")

    def run(self):
        print("====== welcome staff 👨‍💼======")
        self.menu()
        start = True
        while start == True:
            option = input("cmd: ").strip().lower()
            if option == "create":
                self.createUser()
            elif option == "view":
                self.viewAllCustormer()
            elif option == "deposit":
                self.deposit()
            elif option =="restrict":
                self.restrictAccount()
            elif option == "re-activate":
                self.reactivateAccount()
            elif option == "balance":
                self.checkBalance()
            elif option == "withdraw":
                self.withdrawal()
            elif option == "delete":
                self.deleteUserAccount()
            elif option == "menu":
                self.menu()
            elif option == "exit":
                start = False
                break
            else:
                print("unknown command")
             
        