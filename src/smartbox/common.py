def read_int(prompt, min_value, max_value):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print(f"Input error: please enter a whole number from {min_value} or {max_value}")
            continue

        if min_value <= value <= max_value:
            return value

        print(f"Error: enter a number between {min_value} and {max_value}")


def ask_yes_no(prompt):
    while True:
        answer = input(prompt).lower().strip()

        if answer == "y":
            return True
        if answer == "n":
            return False

        print("Input error: please enter y or n")