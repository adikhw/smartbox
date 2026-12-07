def read_int(prompt, min_value, max_value):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Input error: please enter a whole number")
            continue

        if min_value <= value <= max_value:
            return value

        print(f"Error: enter a number between {min_value} and {max_value}")