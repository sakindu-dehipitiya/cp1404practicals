"""
CP1404/CP5632 - Practical
Program to determine score status
"""

import random

def main():
    """
    Get score and display result
    """
    score = float(input("Enter score: "))
    result = get_result(score)
    print(result)
    random_score = random.randint(0, 100)
    random_score_result = get_result(random_score)
    print(random_score_result)


def get_result(score):
    """Get result based on score"""
    if score < 0 or score > 100:
        return "Invalid score"
    elif score >= 90:
        return "Excellent"
    elif score >= 50:
        return "Passable"
    else:
        return "Bad"