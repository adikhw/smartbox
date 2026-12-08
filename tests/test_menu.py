import pytest

from smartbox.menu import get_items, run_menu


def fake_input(monkeypatch, answers):
    """Replace input() so it returns the given answers one by one."""
    iterator = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(iterator))


def make_items(calls):
    """Two fake menu items that record when they are called."""
    return [
        ("First", lambda: calls.append("first")),
        ("Second", lambda: calls.append("second")),
    ]


def test_run_menu_calls_chosen_items(monkeypatch):
    calls = []
    fake_input(monkeypatch, ["2", "1", "0"])

    run_menu(make_items(calls))

    assert calls == ["second", "first"]


@pytest.mark.parametrize("bad_answer", ["9", "x"])
def test_run_menu_rejects_bad_choice(monkeypatch, capsys, bad_answer):
    calls = []
    items = make_items(calls)

    # Output of a clean run, used as the baseline
    fake_input(monkeypatch, ["0"])
    run_menu(items)
    clean_output = capsys.readouterr().out

    fake_input(monkeypatch, [bad_answer, "0"])
    run_menu(items)
    bad_output = capsys.readouterr().out

    assert calls == []
    # The error message makes the output longer than a clean run
    assert len(bad_output) > len(clean_output)


def test_run_menu_with_no_items(monkeypatch):
    fake_input(monkeypatch, ["0"])

    run_menu([])


def test_get_items_shape():
    for title, function in get_items():
        assert isinstance(title, str)
        assert callable(function)