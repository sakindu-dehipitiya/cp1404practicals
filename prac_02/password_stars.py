"""
CP1404/CP5632 - Practical
Program to get valid password and print asterisks
"""

def main():
    """
    Get password and print asterisks
    """
    password = get_password()
    print_asterisks(password)


def print_asterisks(password):
    """
    Display asterisks line of password length
    """
    print("*" * len(password))


def get_password():
    """
    Get valid password
    """
    minimum_password_length = 5
    password = input("Enter your password: ")
    while len(password) < minimum_password_length:
        print("Password length should be greater than 5")
        password = input("Enter your password: ")
    return password


main()