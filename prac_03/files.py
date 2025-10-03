"""
CP1404/CP5632 - Practical
File handling
"""

FILENAME = "name.txt"

#1
name = input("Enter your name: ")
out_file = open(FILENAME, "w")
print(name, file=out_file)
out_file.close()

#2
in_file = open(FILENAME)
name = in_file.read().strip()
print(f"Hi {name}!")
in_file.close()

#3
with open("numbers.txt") as in_file:
    first_number = int(in_file.readline())
    second_number = int(in_file.readline())
    total = first_number + second_number
    print(f"Total is {total}")

#4
with open("numbers.txt") as in_file:
    total = 0
    for line in in_file:
        total += int(line)
    print(f"Total is {total}")