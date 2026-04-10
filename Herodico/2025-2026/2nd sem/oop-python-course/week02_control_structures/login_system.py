correct_username_khb = "admin"
correct_password_khb = "1234"
attempts_khb = 0

while attempts_khb < 3:
    userName_khb = input("Enter username: ")
    password_khb = input("Enter password: ")
    
    if userName_khb == correct_username_khb and password_khb == correct_password_khb:
        print("Login Successful")
        break
    else:
        print("Invalid Credentials")
        attempts_khb += 1

if attempts_khb == 3:
    print("Account Locked")
