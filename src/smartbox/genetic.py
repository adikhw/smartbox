import string

ALPHABET = string.ascii_uppercase + " "
TOURNAMENT_SIZE = 3
ELITE_COUNT = 2


def fitness(candidate, target):
    if len(candidate) != len(target):
        raise ValueError
    score = 0
    for x, y in zip(candidate, target):
        if x == y:
            score = score + 1
    return score
