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


