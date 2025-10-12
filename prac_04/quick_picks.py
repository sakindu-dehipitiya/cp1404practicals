"""
CP1404/CP5632 Practical - Suggested Solution
Quick pick program
"""

from random import randint

NUMBERS_PER_LINE = 6
MINIMUM_RANDOM_NUMBER = 1
MAXIMUM_RANDOM_NUMBER = 45

number_of_quick_picks = int(input("How many quick picks? "))
for i in range(number_of_quick_picks):
    last_created_random_number = None
    random_numbers = []
    while len(random_numbers) != NUMBERS_PER_LINE:
        last_created_random_number = randint(MINIMUM_RANDOM_NUMBER, MAXIMUM_RANDOM_NUMBER)
        if last_created_random_number not in random_numbers:
            random_numbers.append(last_created_random_number)
    print(" ".join(sorted(f"{random_number:2}" for random_number in random_numbers)))
