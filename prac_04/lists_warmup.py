"""
CP1404/CP5632 Practical - Suggested Solution
Lists "warm-up"
"""

numbers = [3, 1, 4, 1, 5, 9, 2]

# numbers[0] --> 3
# numbers[-1] --> 2
# numbers[3] --> 1
# numbers[:-1] --> [3, 1, 4, 1, 5, 9]
# numbers[3:4] --> [1]
# 5 in numbers --> True
# 7 in numbers --> False
# "3" in numbers --> False
# numbers + [6, 5, 3] --> Don't know

numbers[0] = "ten"
numbers[-1] = 1
print(numbers[2:])
print(f"9 is{ " not" if 9 in numbers else "" } an element of numbers")