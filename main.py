from banking.signup import signup, load_customers
from banking.signin import signin
load_customers()
while True:
    try:
        print("""==== Welcome to Python Bank ====
            1. Sign up
            2. Sign in
            3. Exit
            """)
        choice = int(input("Enter your choice: "))
        match choice:
            case 1:
                signup()
            case 2:
                signin()
            case 3:
                print("Thank you!")
                break
            case _:
                print("Invalid choice")
    except Exception as e:
        print("Error:", e)