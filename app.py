from manager import Manager
from staff import Staff
from user import User

#project: build a banking system(to be submitted last week of October)
#1. has manager user
#2. have staff users
#3. have customer users
"""
a. manager can be able to :
1. add staff
2. view all staff
3. remove staff
4. change staff password
5. restrict customer account(can only accept money)
6. view all customers
7. update/reset customer account balance
8. generate report(additional task)

b. staff should be able to:
1. create account for customer
2. deposit/ credit customer account
3. withdraw money for customer(user password required)
4. check custormers account balance
5. restrict custormers account
6. re-activate restricted account

c. custormers should ba able to:
1. transfer money to other current and active users
2. check account balance
3. restrict their account 
"""

def app():
    print("===== welcome to Shalom Bank App =====")
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()
    entityIdentifier = username[-2] + username[-1]
    if entityIdentifier == "-m":
        boss = Manager()
        boss.validateManager(username, password)
    elif entityIdentifier == "-s":
        staff = Staff()
        staff.validateStaff(username, password)
    elif entityIdentifier != "-m" or entityIdentifier != "-s":
        user  = User(username, password)
        user.run()

app()
