"""
CP1404/CP5632 Practical
Data file -> lists program
"""

FILENAME = "subject_data.txt"


def main():
    """Print loaded subject data from file"""
    subjects = get_subject_data(FILENAME)
    for subject in subjects:
        print(f"{subject[0]} is taught by {subject[1]} and has {subject[2]} students")


def get_subject_data(filename=FILENAME):
    """Read data from file formatted like: subject, lecturer, number of students."""
    in_file = open(filename)
    subjects = []
    for line in in_file:
        print(line)  # See what a line looks like
        print(repr(line))  # See what a line really looks like
        line = line.strip()  # Remove the \n
        subject_data = line.split(',')  # Separate the data into its parts
        print(subject_data)  # See what the subject_data look like (notice the integer is a string)
        subject_data[2] = int(subject_data[2])  # Make the number an integer (ignore PyCharm's warning)
        print(subject_data)  # See if that worked
        print("----------")
        subjects.append(subject_data)
    in_file.close()
    return subjects


main()