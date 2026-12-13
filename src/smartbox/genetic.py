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


def crossover(parent_a, parent_b):
    length = len(parent_a)
    if length != len(parent_b):
        raise ValueError
    if length < 2:
        return parent_a

    point = random.randint(1, length - 1)
    return parent_a[:point] + parent_b[point:]


def mutate(individual, rate):
    result = ""
    for char in individual:
        if random.random() < rate:
            result = result + random.choice(ALPHABET)
        else:
            result = result + char
    return result


def next_generation(population, target, mutation_rate, tournament_size, elite_count):
    ranked = sorted(
        population,
        key=lambda candidate: fitness(candidate, target),
        reverse=True,
    )
    new_population = ranked[:elite_count]

    while len(new_population) < len(population):
        parent_a = select_parent(population, target, tournament_size)
        parent_b = select_parent(population, target, tournament_size)
        child = crossover(parent_a, parent_b)
        child = mutate(child, mutation_rate)
        new_population.append(child)

    return new_population


def evolve(target, population_size=200, mutation_rate=0.01, max_generations=2000):
    population = make_population(population_size, len(target))
    best = max(population, key=lambda candidate: fitness(candidate, target))
    history = [fitness(best, target)]
    generation = 0

    while fitness(best, target) < len(target) and generation < max_generations:
        population = next_generation(
            population,
            target,
            mutation_rate,
            TOURNAMENT_SIZE,
            ELITE_COUNT,
        )
        best = max(population, key=lambda candidate: fitness(candidate, target))
        history.append(fitness(best, target))
        generation = generation + 1

    return (best, generation, history)


def run():
    while True:
        text = input("Target sentence [HELLO WORLD]: ").strip()
        if not text:
            target = "HELLO WORLD"
        else:
            target = text.upper()

        if all(char in ALPHABET for char in target):
            break
        print("Use only letters A-Z and spaces.")

    population = make_population(200, len(target))
    generation = 0

    while True:
        best = max(population, key=lambda candidate: fitness(candidate, target))
        score = fitness(best, target)
        done = score == len(target)

        if generation % 10 == 0 or done:
            print(
                f"Generation {generation:4d} | best: {best} | "
                f"fitness {score:2d}/{len(target)}"
            )

        if done or generation >= 2000:
            break

        population = next_generation(
            population,
            target,
            0.01,
            TOURNAMENT_SIZE,
            ELITE_COUNT,
        )
        generation = generation + 1

    print(f"Done in {generation} generations.")

