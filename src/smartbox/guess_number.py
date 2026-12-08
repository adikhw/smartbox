def next_guess(low, high):
    return (low + high) // 2 


def narrow_range(low, high, guess, feedback):
    if feedback == "h":
        return (guess + 1, high)
    if feedback == "l":
        return (low, guess - 1)
    raise ValueError(F"Unknown feedback: {feedback}")



def is_range_empty(low, high):
    return (low > high)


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



