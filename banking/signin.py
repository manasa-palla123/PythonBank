from banking.signup import customers
from banking.services.withdraw import withdraw
from banking.services.deposit import deposit
from banking.services.balance import check_balance
from banking.services.logout import logout

def signin():
    username = input("Enter username: ")
    password = input("Enter password: ")
    curruser = None
    for user in customers:
        if username == user['username'] and password == user['password']:
            curruser = user
            break
    if curruser is None:
        print("Invalid credentials")
        return
    while True:
        try:
            print("""====Python Bank Services====
            1. Withdraw
            2. Deposit
            3. Check Balance
            4. Logout
            """)
            choice = int(input("Enter your choice: "))
            match choice:
                case 1:
                    withdraw(curruser)
                case 2:
                    deposit(curruser)
                case 3:
                    check_balance(curruser)
                case 4:
                    logout()
                    break
                case _:
                    print("Invalid choice")
        except Exception as e:
            print("An error occurred:", e)
