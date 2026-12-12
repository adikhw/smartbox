import pytest

from smartbox.tictactoe import (
    available_moves,
    board_from_string,
    find_best_move,
    format_board,
    run,
    winner,
)


def fake_input(monkeypatch, answers):
    """Replace input() so it returns the given answers one by one."""
    iterator = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(iterator))


def first_available_move(board, bot, human):
    """A predictable bot for testing the game loop."""
    return available_moves(board)[0]


@pytest.mark.parametrize(
    "text, expected",
    [
        (".........", ["."] * 9),
        ("xox......", ["X", "O", "X", ".", ".", ".", ".", ".", "."]),
    ],
)
def test_board_from_string(text, expected):
    assert board_from_string(text) == expected


@pytest.mark.parametrize("text", ["", "........", ".........x", "XX.XX.XX?"])
def test_board_from_string_rejects_bad_length_or_characters(text):
    with pytest.raises(ValueError):
        board_from_string(text)


def test_format_board_numbers_empty_cells():
    board = board_from_string("XO.......")

    assert format_board(board) == (
        " X | O | 3\n"
        "---+---+---\n"
        " 4 | 5 | 6\n"
        "---+---+---\n"
        " 7 | 8 | 9"
    )


@pytest.mark.parametrize(
    "board, expected",
    [
        ("XXX......", "X"),
        ("...OOO...", "O"),
        ("X..X..X..", "X"),
        ("..O..O..O", "O"),
        ("X...X...X", "X"),
        ("..O.O.O..", "O"),
        ("XOXXOOOXX", None),
        (".........", None),
    ],
)
def test_winner(board, expected):
    assert winner(board_from_string(board)) == expected


def test_available_moves():
    assert available_moves(board_from_string("XO.......")) == [2, 3, 4, 5, 6, 7, 8]


def test_find_best_move_takes_the_win():
    board = board_from_string("XX.......")

    assert find_best_move(board, "X", "O") == 2


def test_find_best_move_blocks_the_opponent():
    board = board_from_string("OO.......")

    assert find_best_move(board, "X", "O") == 2


def test_find_best_move_returns_none_when_full():
    board = board_from_string("XOXXOOOXX")

    assert find_best_move(board, "X", "O") is None


def test_run_human_first_alternates_turns_and_wins(monkeypatch, capsys):
    monkeypatch.setattr("smartbox.tictactoe.find_best_move", first_available_move)
    fake_input(monkeypatch, ["y", "1", "4", "7", "n"])

    run()

    output = capsys.readouterr().out
    assert "You win!" in output
    assert "Draw!" not in output


def test_run_human_second_gets_a_turn(monkeypatch, capsys):
    monkeypatch.setattr("smartbox.tictactoe.find_best_move", first_available_move)
    fake_input(monkeypatch, ["n", "5", "3", "7", "n"])

    run()

    output = capsys.readouterr().out
    assert "You win!" in output
    assert "Draw!" not in output


def test_run_retries_a_taken_square(monkeypatch, capsys):
    monkeypatch.setattr("smartbox.tictactoe.find_best_move", first_available_move)
    fake_input(monkeypatch, ["y", "5", "1", "2", "3", "8", "9", "7", "n"])

    run()

    output = capsys.readouterr().out
    assert "That square is taken" in output
    assert "You win!" in output
