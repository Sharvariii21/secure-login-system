
# Login Security System
# Stored credentials (Demo Only)

correct_username = "admin"
correct_password = "1234"

# Input from user
username = input("Enter username: ")
password = input("Enter password: ")

# Conditions
if username == correct_username:
    if password == correct_password:
        print("Login Successful")
    else:
        print("Incorrect Password")
else:
    print("User not found")

