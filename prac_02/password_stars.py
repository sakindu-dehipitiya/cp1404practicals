minimum_password_length = 5
password = input("Enter your password: ")
while len(password) < minimum_password_length:
    print("Password length should be greater than 5")
    password = input("Enter your password: ")

print("*" * len(password))