from smartbox.common import ask_choice, ask_yes_no

LOW = 1
HIGH = 100


def next_guess(low, high):
    return (low + high) // 2


def narrow_range(low, high, guess, feedback):
    if feedback == "h":
        return (guess + 1, high)
    if feedback == "l":
        return (low, guess - 1)
    raise ValueError(f"Unknown feedback: {feedback}")


def is_range_empty(low, high):
    return low > high


def solve(secret, low, high):
    if secret < low or secret > high:
        raise ValueError

    guesses = []
    while True:
        guess = next_guess(low, high)
        guesses.append(guess)

        if guess == secret:
            return guesses

        if guess < secret:
            feedback = "h"
        else:
            feedback = "l"
        (low, high) = narrow_range(low, high, guess, feedback)


def solve_all(low, high):
    result = {}
    for secret in range(low, high + 1):
        result[secret] = len(solve(secret, low, high))
    return result


def run():
    print(f"Think of a number between {LOW} and {HIGH}, then press Enter.")
    input()

    low = LOW
    high = HIGH
    count = 0

    while True:
        if is_range_empty(low, high):
            print("Something doesn't add up. Check your answers.")
            break

        guess = next_guess(low, high)
        count = count + 1
        feedback = ask_choice(
            f"Is it {guess}? (h = higher, l = lower, c = correct): ",
            ["h", "l", "c"],
        )

        if feedback == "c":
            print(f"Got it in {count} guesses!")
            break

        low, high = narrow_range(low, high, guess, feedback)

    if ask_yes_no("Show demo? (y/n): "):
        results = solve_all(LOW, HIGH)

        max_guesses = max(results.values())
        total = len(results)
        average = sum(results.values()) / total
        distribution = {}

        for guesses in results.values():
            distribution[guesses] = distribution.get(guesses, 0) + 1

        print(f"Max guesses: {max_guesses}")
        print(f"Average: {average:.2f}")
        for guesses in sorted(distribution):
            print(f"{guesses} guesses: {distribution[guesses]} numbers")