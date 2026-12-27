def check_balance(user):
    try:
        print("Your current balance:", user['bal'])
    except Exception as e:
        print("Error:", e)