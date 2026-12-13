import random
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


def random_individual(length):
    result = ""
    for _ in range(length):
        result = result + random.choice(ALPHABET)
    return result


def make_population(size, length):
    population = []
    for _ in range(size):
        population.append(random_individual(length))
    return population


def select_parent(population, target, tournament_size):
    contestants = random.choices(population, k=tournament_size)
    return max(contestants, key=lambda candidate: fitness(candidate, target))

