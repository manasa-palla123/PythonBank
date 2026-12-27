from banking.signup import save_customers
def deposit(user):
    try:
        amount = int(input("Enter your deposit amount: "))
        if amount > 0:
            user['bal'] += amount
            save_customers()
            print("Deposit successful")
        else:
            print("Invalid amount")
    except Exception as e:
        print("Error:", e)