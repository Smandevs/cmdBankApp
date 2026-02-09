import json
import os
from staff import Staff

class Manager(Staff):
        def __init__(self):
                super().__init__()
                initial_dir = os.path.dirname(os.path.abspath(__file__))
                self.managerFilePath = os.path.join(initial_dir,"managerDb.json")
                # self.managerFilePath = "C:\\Users\\shalom\\Desktop\\HIIT_SIWES\\PYTHON\\PYTHONPROJECTS\\cmdBankProject\\managerDB.json"

        def addManager(self):#create user account function
                name = input("your Manager's name: ")
                username = input("enter Manger's username: ")
                password = input("enter Manger's new password: ")
                password2 = input("enter password again: ")

                staff = {
                        "name": name,
                        "username": username + "-m",
                        "password": password2,
                }
        
                if password == password2:
                        with open(self.managerFilePath, "r") as f:
                                data = json.load(f) #loads the list db storing user objects 
                        data.append(staff)
                        with open(self.managerFilePath, 'w') as f:
                                json.dump(data, f, indent=4)
                        print("Manager successfully added")
                else:
                        print("invalid entry, try again")
                        self.addManager()
        def createStaff(self):#create user account function
                name = input("enter staff name: ")
                username = input("enter staff username: ")
                password = input("enter staff new password: ")
                password2 = input("enter password again: ")

                staff = {
                        "name": name,
                        "username": username + "-s",
                        "password": password2,
                }
        
                if password == password2:
                        with open(self.staffFilepath, "r") as f:
                                data = json.load(f) #loads the list db storing user objects 
                        data.append(staff)
                        with open(self.staffFilepath, 'w') as f:
                                json.dump(data, f, indent=4)
                        print("staff successfully added")
                else:
                        print("invalid entry, try again")
                        self.createStaff()
        def viewAllStaff(self):
                db = self.staffDBAPI()
                print(" 📜    STAFF NAME       |      STAFF USERNAME      |   STAFF PASSWORD    ")
                counter = 1
                for user in db:
                        print(f"{counter}. {user["name"]}   |   {user["username"]}   |   {user["password"]}")
                        counter += 1
        def deleteStaffAccount(self):
                credentials = self.StaffParameters()
                db = self.staffDBAPI()
                usernameParm, passwordParm = credentials
                db = [
                        d for d in db
                        if not (d.get("username") == usernameParm and d.get("password") == passwordParm)
                ]
                with open(self.staffFilepath, 'w') as f:
                        json.dump(db, f, indent=4) 
                        print(f"{usernameParm} account has successfully been deleted")
        def validateManager(self, username, password):
                db = self.manDBAPI()
                found = False
                for user in db:
                        if user["username"] == username and user["password"] == password:
                                found = True
                                print("login successfull.")
                                self.main()
                if not found:
                        print("could not find account associated with user login credentials")
        def changeStaffPassword(self):
                credentials = self.StaffParameters()
                db = self.staffDBAPI()
                found = False
                for user in db:
                        if user["username"] == credentials[0] and user["password"] == credentials[1]:
                                newPassword = input("enter new password: ")
                                user["password"] = newPassword
                                with open(self.staffFilepath, 'w') as f:
                                        json.dump(db, f, indent=4)
                                        print(f"{user["username"]} password has been changed successfully.")
                                found = True
                                break
                if not found:
                        print("could not find account associated with user login credentials")
        def resetCustomerBalance(self):
                pass
        def StaffParameters(self):# returns login data as a list
                username = input("enter username: ")
                password = input("enter password: ")
                loginData = [username, password]
                return loginData

        def staffDBAPI(self):
                with open(self.staffFilepath, "r") as f:
                        data = json.load(f) #loads the list db storing user objects
                        return data
        def manDBAPI(self):
                with open(self.managerFilePath, "r") as f:
                        data = json.load(f) #loads the list db storing user objects
                        return data 
        def managerMenu(self):
                print("please enter the following command below to proceed 👇")
                print("- enter 'create' to add a customer")
                print("- enter 'create-staff' to add a staff")
                print("- enter 'create-manager' to add a manager")
                print("- enter 'customers' to view all customers")
                print("- enter 'staffs' to view all customers")
                print("- enter 'restrict' to deactivate customer account")
                print("- enter 're-activate' to re-activate customer account")
                print("- enter 'change-s-password' to change staff password")
                print("- enter 'del-customer' to delete customer account")
                print("- enter 'del-staff' to delete staff account")
                print("- enter 'menu' for menu")
                print("- enter 'exit' to log out")
        
        def main(self):
                print("====== Welcome Manager 🤵======")
                self.managerMenu()
                start = True
                while start == True:
                        option = input("cmd: ").strip().lower()
                        if option == "customers":
                                self.viewAllCustormer()
                        elif option == "create":
                                self.createUser()
                        elif option == "create-staff":
                                self.createStaff()
                        elif option == "create-manager":
                                self.addManager()
                        elif option == "staffs":
                                self.viewAllStaff()
                        elif option == "del-staff":
                                self.deleteStaffAccount()
                        elif option =="restrict":
                                self.restrictAccount()
                        elif option == "re-activate":
                                self.reactivateAccount()
                        elif option == "balance":
                                self.checkBalance()
                        elif option == "change-s-password":
                                self.changeStaffPassword()
                        elif option == "del-customer":
                                self.deleteUserAccount()
                        elif option == "menu":
                                self.managerMenu()
                        elif option == "exit":
                                start = False
                                break
                        else:
                                print("unknown command❗❗❗ 😑 \npls try again")
