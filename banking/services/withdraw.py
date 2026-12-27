from banking.signup import save_customers
def withdraw(user):
    try:
        amount = int(input("Enter your withdrawal amount: "))
        if 0 < amount <= user['bal']:
            user['bal'] -= amount
            save_customers()
            print("Withdrawal successful")
        else:
            print("Insufficient funds")
    except Exception as e:
        print("Error:", e)