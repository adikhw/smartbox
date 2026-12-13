from collections import deque

import pytest

from smartbox.pathfinder import (
    MAPS,
    draw_path,
    find_path,
    manhattan,
    neighbors,
    parse_map,
    reconstruct_path,
    run,
)


def fake_input(monkeypatch, answers):
    """Replace input() so it returns the given answers one by one."""
    iterator = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(iterator))


def bfs_distance(grid, start, goal):
    """Shortest path length using a plain breadth-first search."""
    queue = deque([(start, 0)])
    seen = {start}

    while queue:
        cell, distance = queue.popleft()
        if cell == goal:
            return distance
        for neighbor in neighbors(grid, cell):
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append((neighbor, distance + 1))

    return None


@pytest.mark.parametrize(
    "index, start, goal",
    [
        (0, (0, 0), (0, 8)),
        (1, (0, 0), (2, 4)),
        (2, (0, 0), (0, 4)),
    ],
)
def test_parse_map_finds_start_and_goal(index, start, goal):
    _, parsed_start, parsed_goal = parse_map(MAPS[index][1])

    assert parsed_start == start
    assert parsed_goal == goal


@pytest.mark.parametrize(
    "lines",
    [
        ["...", "..G"],
        ["S....", "..G..", "...G."],
        ["S..", "...."],
        ["S..", "..?", "..G"],
        [],
    ],
)
def test_parse_map_rejects_invalid_maps(lines):
    with pytest.raises(ValueError):
        parse_map(lines)


@pytest.mark.parametrize(
    "a, b, expected",
    [
        ((0, 0), (0, 8), 8),
        ((2, 3), (2, 3), 0),
        ((1, 2), (4, 6), 7),
        ((0, 8), (0, 0), 8),
    ],
)
def test_manhattan(a, b, expected):
    assert manhattan(a, b) == expected
    assert manhattan(b, a) == expected


@pytest.mark.parametrize(
    "cell, expected",
    [
        ((0, 0), {(1, 0), (0, 1)}),
        ((0, 2), {(1, 2), (0, 1)}),
        ((0, 8), {(0, 7), (1, 8)}),
        ((3, 2), {(2, 2), (4, 2), (3, 1)}),
    ],
)
def test_neighbors(cell, expected):
    grid, _, _ = parse_map(MAPS[0][1])

    assert set(neighbors(grid, cell)) == expected


def test_reconstruct_path():
    came_from = {(0, 1): (0, 0), (0, 2): (0, 1)}

    assert reconstruct_path(came_from, (0, 0), (0, 2)) == [
        (0, 0),
        (0, 1),
        (0, 2),
    ]


def test_find_path_on_wall_map():
    grid, start, goal = parse_map(MAPS[0][1])

    path = find_path(grid, start, goal)

    assert len(path) == 19
    assert path[0] == start
    assert path[-1] == goal
    assert all(manhattan(a, b) == 1 for a, b in zip(path, path[1:]))
    assert all(grid[row][col] != "#" for row, col in path)


def test_find_path_returns_none_when_blocked():
    grid, start, goal = parse_map(MAPS[1][1])

    assert find_path(grid, start, goal) is None


def test_find_path_on_straight_line():
    grid, start, goal = parse_map(MAPS[2][1])

    assert find_path(grid, start, goal) == [
        (0, 0),
        (0, 1),
        (0, 2),
        (0, 3),
        (0, 4),
    ]


def test_find_path_when_start_is_goal():
    grid, start, _ = parse_map(MAPS[2][1])

    assert find_path(grid, start, start) == [start]


def test_find_path_with_surrounded_start():
    grid, start, goal = parse_map(["#S#", "###", "..G"])

    assert find_path(grid, start, goal) is None


def test_draw_path_on_straight_line():
    grid, start, goal = parse_map(MAPS[2][1])

    assert draw_path(grid, find_path(grid, start, goal)) == ["S***G"]


def test_draw_path_on_wall_map_leaves_the_map_untouched():
    grid, start, goal = parse_map(MAPS[0][1])
    original = grid[:]

    result = draw_path(grid, find_path(grid, start, goal))
    drawn = "\n".join(result)

    assert drawn.count("*") == 17
    assert drawn.count("#") == 5
    assert "S" in drawn
    assert "G" in drawn
    assert grid == original


@pytest.mark.parametrize(
    "lines",
    [
        MAPS[0][1],
        MAPS[1][1],
        MAPS[2][1],
        [
            "S....",
            ".##..",
            "....#",
            "#....",
            "....G",
        ],
        [
            "S#...",
            ".#.#.",
            ".#.#.",
            "...#G",
        ],
    ],
)
def test_find_path_matches_bfs(lines):
    grid, start, goal = parse_map(lines)

    path = find_path(grid, start, goal)
    expected = bfs_distance(grid, start, goal)

    if expected is None:
        assert path is None
    else:
        assert len(path) - 1 == expected


def test_run_prints_a_path(monkeypatch, capsys):
    fake_input(monkeypatch, ["3", "n"])

    run()

    output = capsys.readouterr().out
    assert "Path found: 4 steps." in output
    assert "S***G" in output
