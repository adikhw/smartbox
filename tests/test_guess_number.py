import re

import pytest

from smartbox.guess_number import (
    HIGH,
    LOW,
    is_range_empty,
    narrow_range,
    next_guess,
    run,
    solve,
    solve_all,
)


def fake_input(monkeypatch, answers):
    """Replace input() so it returns the given answers one by one."""
    iterator = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(iterator))


@pytest.mark.parametrize(
    "low, high, expected",
    [
        (1, 100, 50),
        (1, 10, 5),
        (3, 4, 3),
        (5, 5, 5),
    ],
)
def test_next_guess(low, high, expected):
    assert next_guess(low, high) == expected


def test_narrow_range_higher():
    assert narrow_range(1, 100, 50, "h") == (51, 100)


def test_narrow_range_lower():
    assert narrow_range(1, 100, 50, "l") == (1, 49)


def test_narrow_range_unknown_feedback():
    with pytest.raises(ValueError):
        narrow_range(1, 100, 50, "x")


@pytest.mark.parametrize(
    "low, high, expected",
    [
        (1, 100, False),
        (5, 5, False),
        (6, 5, True),
    ],
)
def test_is_range_empty(low, high, expected):
    assert is_range_empty(low, high) is expected


def test_solve_finds_target():
    assert solve(50, 1, 100) == [50]
    assert solve(1, 1, 100) == [50, 25, 12, 6, 3, 1]


def test_solve_guesses_are_in_range():
    guesses = solve(73, 1, 100)

    assert guesses[-1] == 73
    assert all(1 <= guess <= 100 for guess in guesses)


@pytest.mark.parametrize("secret", [0, 101])
def test_solve_rejects_secret_out_of_range(secret):
    with pytest.raises(ValueError):
        solve(secret, 1, 100)


def test_solve_all_covers_every_secret():
    results = solve_all(1, 100)

    assert set(results) == set(range(1, 101))
    assert max(results.values()) == 7
    assert all(guess_count >= 1 for guess_count in results.values())


def test_solve_all_respects_custom_range():
    results = solve_all(10, 20)

    assert set(results) == set(range(10, 21))


def test_run_correct_on_first_guess(monkeypatch, capsys):
    fake_input(monkeypatch, ["", "c", "n"])

    run()

    assert "Got it in 1 guesses!" in capsys.readouterr().out


def test_run_narrows_after_higher(monkeypatch, capsys):
    fake_input(monkeypatch, ["", "h", "c", "n"])

    run()

    output = capsys.readouterr().out

    assert "Got it in 2 guesses!" in output


def test_run_retries_bad_feedback(monkeypatch, capsys):
    fake_input(monkeypatch, ["", "x", "c", "n"])

    run()

    output = capsys.readouterr().out

    assert "Please choose one of h, l, c" in output
    assert "Got it in 1 guesses!" in output


def test_run_detects_impossible_answers(monkeypatch, capsys):
    # Always "higher" can never end, so the range must run empty.
    fake_input(monkeypatch, ["", "h", "h", "h", "h", "h", "h", "h", "n"])

    run()

    assert "Something doesn't add up" in capsys.readouterr().out


def test_run_shows_demo_statistics(monkeypatch, capsys):
    fake_input(monkeypatch, ["", "c", "y"])

    run()

    output = capsys.readouterr().out
    assert f"Think of a number between {LOW} and {HIGH}" in output
    assert "Max guesses: 7" in output
    assert "Average: 5.80" in output

    distribution = {
        int(count): int(numbers)
        for count, numbers in re.findall(r"(\d+) guesses: (\d+) numbers", output)
    }
    assert set(distribution) == set(range(1, 8))
    assert sum(distribution.values()) == 100
