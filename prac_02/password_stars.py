
def main():
    password = get_password()
    print_asterisks(password)


def print_asterisks(password):
    print("*" * len(password))


def get_password():
    minimum_password_length = 5
    password = input("Enter your password: ")
    while len(password) < minimum_password_length:
        print("Password length should be greater than 5")
        password = input("Enter your password: ")
    return password


main()