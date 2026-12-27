import csv
customers = []
def load_customers():
    with open('customers.csv', 'r') as f:
        reader = csv.DictReader(f)
        for user in reader:
            user['bal'] = int(user['bal'])
            customers.append(user)
def save_customers():
    with open('customers.csv', 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['name', 'username', 'password', 'bal'])
        writer.writeheader()
        writer.writerows(customers)
        
def signup():
    try:
        name = input("Enter your Name: ")
        username = input("Enter your Username: ")
        password = input("Enter your Password: ")
        cpassword = input("Confirm Password: ")
        if password == cpassword:
            bal = int(input("Enter your Balance: "))
            user = {
                'name': name,
                'username': username,
                'password': password,
                'bal': bal
            }
            customers.append(user)
            save_customers()
            print("User created successfully")
        else:
            print("Passwords didn't match")
    except Exception as e:
        print("An error occurred:", e)