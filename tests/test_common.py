import pytest

from smartbox.common import ask_yes_no, read_int


def fake_input(monkeypatch, answers):
    """Replace input() so it returns the given answers one by one."""
    iterator = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(iterator))


def test_read_int_valid_answer(monkeypatch):
    fake_input(monkeypatch, ["5"])

    assert read_int("Number: ", 1, 10) == 5


def test_read_int_rejects_text(monkeypatch, capsys):
    fake_input(monkeypatch, ["abc", "7"])

    assert read_int("Number: ", 1, 10) == 7
    assert capsys.readouterr().out != ""


@pytest.mark.parametrize(
    "answers, expected",
    [
        (["0", "3"], 3),
        (["11", "10"], 10),
        (["", "2"], 2),
        ([" 3 "], 3),
    ],
)
def test_read_int_edge_cases(monkeypatch, answers, expected):
    fake_input(monkeypatch, answers)

    assert read_int("Number: ", 1, 10) == expected


@pytest.mark.parametrize(
    "answer, expected",
    [("y", True), ("Y", True), ("n", False), ("N", False)],
)
def test_ask_yes_no(monkeypatch, answer, expected):
    fake_input(monkeypatch, [answer])

    assert ask_yes_no("Continue? ") is expected


def test_ask_yes_no_asks_again(monkeypatch):
    fake_input(monkeypatch, ["maybe", "y"])

    assert ask_yes_no("Continue? ") is True