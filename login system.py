#login system with security check
correct_username = "admin"
correct_password = "password123"

attempts = 0
while attempts < 3:
    username = input ("enter your username")
    password =  input("enter your password")

    if len(password) < 8:
        print("warning:  weak password")
    if username == correct_username and password == correct_password:
            print("login successful")
            break
    else:
            print("login failed")
            attempts += 1
            print("attempts left:", 3 - attempts)
if attempts == 3:
    print("account blocked")

