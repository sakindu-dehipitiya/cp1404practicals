"""
CP1404/CP5632 - Practical
Program to display menu
"""

from score import get_result

def main():
    """Display menu to get score, print result and asterisks"""
    score = get_score()
    print("Select one option: (G)et a valid score\n(P)rint result\n(S)how stars\n(Q)uit")
    choice = input("Enter choice>> ").lower()
    while choice != "q":
        if choice == "g":
            score = get_score()
        elif choice == "p":
            result = get_result(score)
            print(result)
        elif choice == "s":
            print_asterisks(score)
        else:
            print("Invalid choice")
        print("Select one option: (G)et name\n(P)rint a line\nPrint a (R)andom number")
        choice = input("Enter choice>> ").lower()
    print(f"Goodbye!")


def get_score():
    """Get valid score"""
    score = int(input("Enter the score: "))
    while score < 0 or score > 100:
        print("Score must be between 0 - 100")
        score = int(input("Enter the score: "))
    return score


def print_asterisks(length):
    """Print asterisk line of length 'length'"""
    print("*" * length)