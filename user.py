import json
import os
class User:
    def __init__(self,username, password):
        initial_dir = os.path.dirname(os.path.abspath(__file__))
        self.userFilepath = os.path.join(initial_dir,"userDb.json")
        found = False
        with open(self.userFilepath, "r") as f:
            data = json.load(f) #loads the list db storing user objects
            for user in data:
                if user["username"] == username and user["password"] == password:
                    self.username = user["username"]
                    self.password = user["password"]
                    self.balance = user["balance"]
                    self.name = user["name"]
                    self.pin = user["pin"]
                    self.status = user["status"]
                    self.accountNumber = user["accountNumber"]
                    found =True
                    break
            if not found:
                print(f"account username: {username} does not exist.")

    def accountBalance(self):
        print(f"your account balance is {self.balance}\n")

    def accountInfo(self):
        print(f"|name: {self.name}\n|username: {self.username}\n|balance: {self.balance}\n|accountNo: {self.accountNumber}\n|status: {self.status}\n")

    def dbAPI(self):
        with open(self.userFilepath, "r") as f:
            data = json.load(f) #loads the list db storing user objects
            return data
        
    def transfer(self):
        db = self.dbAPI()
        accountno = int(input("enter accountNo: ").strip())
        found = False
        for user in db:
            if user["accountNumber"] == accountno and self.status == "active":
                print(f" do you want to transfer to user {user["name"]}, accountNo: {user["accountNumber"]} ?")
                cmd = input("enter 'y' to continue\nenter 'n' to stop: ").strip()
                if cmd == "y":
                    amount = int(input("enter amount: ").strip())
                    pin = input("enter pin: ").strip()
                    if self.balance >= amount and pin == self.pin:
                        self.balance -= amount
                        user["balance"] += amount
                        with open(self.userFilepath, 'w') as f:
                            json.dump(db, f, indent=4)
                        for me in db:
                            if me["username"] == self.username:
                                me["balance"] = self.balance
                                with open(self.userFilepath, 'w') as f:
                                    json.dump(db, f, indent=4)
                                print(f"transfer successful, your new balance is {me["balance"]}")

                    elif self.balance < amount:
                        print("insuffient funds")
                    elif self.pin != pin:
                        print("incorrect pin")
                elif cmd == "n":
                    break
            
            found = True
            break
        if not found:
            print(f"accountNo: {accountno} not found")

    def restrictMyAccount(self):
        db = self.dbAPI()
        for user in db:
            if user["username"] == self.username:
                user["status"] = "deactivated"
                with open(self.userFilepath, 'w') as f:
                    json.dump(db, f, indent=4)
                print(f"your account has been successfully {user["status"]}")
                break

    def changePassword(self):
        newPassword = input("enter new password: ").strip()
        db = self.dbAPI()
        for user in db:
            if user["username"] == self.username:
                user["password"] = newPassword
                with open(self.userFilepath, 'w') as f:
                    json.dump(db, f, indent=4)
                print(f"your account password has been changed successfully.\nyour new password is {user["password"][0]}****{user["password"][-1]}")
                break
    def changePin(self):
        newPin = input("enter new pin: ").strip()
        db = self.dbAPI()
        for user in db:
            if user["username"] == self.username:
                user["pin"] = newPin
                with open(self.userFilepath, 'w') as f:
                    json.dump(db, f, indent=4)
                print(f"your account pin has been changed successfully.")
                break
    
    def menu(self):
        print("enter 'account' to view account detail.")
        print("enter 'balance' to view balance.")
        print("enter 'transfer' to transfer.")
        print("enter 'c-pass' to change password.")
        print("enter 'c-pin' to change pin.")
        print("enter 'restrict' to restrict account.")
        print("enter 'menu' for menu.\n")

    def run(self):
        print(f"==== welcome {self.name} ====")
        self.menu()
        start = True
        while start == True:
            option = input("cmd: ").strip().lower()
            if option == "account":
                self.accountInfo()
            elif option == "balance":
                self.accountBalance()
            elif option == "transfer":
                self.transfer()
            elif option =="restrict":
                self.restrictMyAccount()
            elif option == "c-pass":
                self.changePassword()
            elif option == "c-pin":
                self.changePin()
            elif option == "menu":
                self.menu()
            elif option == "exit":
                print("Log-out successful")
                start = False
                break
            else:
                print("unknown command")
             
        
        




    


