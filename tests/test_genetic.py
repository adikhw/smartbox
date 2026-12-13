import random

import pytest

from smartbox.genetic import (
    ALPHABET,
    crossover,
    evolve,
    fitness,
    make_population,
    mutate,
    next_generation,
    random_individual,
    select_parent,
)


def test_fitness_counts_matching_positions():
    assert fitness("HELLO", "HELLO") == 5
    assert fitness("HALLO", "HELLO") == 4
    assert fitness("ZZZZZ", "HELLO") == 0


def test_fitness_rejects_different_lengths():
    with pytest.raises(ValueError):
        fitness("HELLO", "HELLO WORLD")


def test_random_individual_has_the_right_length_and_alphabet():
    random.seed(1)

    individual = random_individual(30)

    assert len(individual) == 30
    assert all(char in ALPHABET for char in individual)


def test_make_population_has_the_right_shape():
    random.seed(2)

    population = make_population(50, 8)

    assert len(population) == 50
    assert all(len(individual) == 8 for individual in population)


def test_select_parent_returns_the_only_candidate():
    random.seed(3)

    assert select_parent(["ONLY"], "ONLY", 3) == "ONLY"


def test_select_parent_favours_the_best_individual():
    random.seed(4)
    perfect = "TARGET"
    population = [perfect] + ["XXXXXX"] * 19

    for _ in range(20):
        assert select_parent(population, "TARGET", 50) == perfect


def test_crossover_splits_both_parents():
    cuts = set()

    for seed in range(100):
        random.seed(seed)
        child = crossover("AAAAAA", "BBBBBB")

        assert len(child) == 6
        cut = len(child) - len(child.lstrip("A"))
        assert child == "A" * cut + "B" * (6 - cut)
        assert 1 <= cut <= 5
        cuts.add(cut)

    assert cuts == {1, 2, 3, 4, 5}


def test_crossover_rejects_different_lengths():
    with pytest.raises(ValueError):
        crossover("AAAA", "BBBBBB")


def test_mutate_with_zero_rate_changes_nothing():
    random.seed(5)

    assert mutate("HELLO", 0) == "HELLO"


def test_mutate_with_full_rate_keeps_length_and_alphabet():
    random.seed(6)

    result = mutate("A" * 10, 1)

    assert len(result) == 10
    assert all(char in ALPHABET for char in result)


def test_mutate_rate_matches_expected_proportion():
    random.seed(7)

    result = mutate("A" * 10000, 0.5)
    changed = sum(char != "A" for char in result)

    assert 0.45 < changed / len(result) < 0.51


def test_next_generation_keeps_size_and_best_individual():
    random.seed(8)
    target = "HELLO"
    population = make_population(30, len(target))
    best = max(population, key=lambda candidate: fitness(candidate, target))

    new_population = next_generation(population, target, 0.01, 3, 2)

    assert len(new_population) == len(population)
    assert best in new_population


def test_next_generation_never_loses_fitness():
    random.seed(9)
    target = "HELLO"
    population = make_population(30, len(target))
    best_fitness = max(fitness(candidate, target) for candidate in population)

    for _ in range(50):
        population = next_generation(population, target, 0.01, 3, 2)
        new_best = max(fitness(candidate, target) for candidate in population)

        assert new_best >= best_fitness
        best_fitness = new_best


def test_evolve_finds_the_target():
    random.seed(42)

    best, generation, _ = evolve("HELLO")

    assert best == "HELLO"
    assert generation < 2000


def test_evolve_with_no_generations():
    random.seed(10)

    best, generation, history = evolve("HELLO", max_generations=0)

    assert generation == 0
    assert len(history) == 1
    assert fitness(best, "HELLO") == history[0]


def test_evolve_history_never_goes_down():
    random.seed(11)

    _, generation, history = evolve("HELLO")

    assert len(history) == generation + 1
    assert all(new >= old for old, new in zip(history, history[1:]))


def test_evolve_is_deterministic_with_the_same_seed():
    random.seed(12)
    first = evolve("HELLO", max_generations=50)

    random.seed(12)
    second = evolve("HELLO", max_generations=50)

    assert first == second
