MAPS = [
    (
        "Wall in the middle",
        [
            "S..#....G",
            "...#.....",
            "...#.....",
            "...#.....",
            "...#.....",
            ".........",
            ".........",
        ],
    ),
    (
        "Blocked",
        [
            "S.#..",
            "..#..",
            "..#.G",
        ],
    ),
    (
        "Straight line",
        [
            "S...G",
        ],
    ),
]


def parse_map(lines):
    if not lines:
        raise ValueError

    width = len(lines[0])
    start = None
    goal = None
    start_count = 0
    goal_count = 0

    for row in range(len(lines)):
        if len(lines[row]) != width:
            raise ValueError

        for col in range(width):
            char = lines[row][col]
            if char == "S":
                start = (row, col)
                start_count = start_count + 1
            elif char == "G":
                goal = (row, col)
                goal_count = goal_count + 1
            elif char not in ("#", "."):
                raise ValueError

    if start_count != 1 or goal_count != 1:
        raise ValueError

    return (lines, start, goal)


def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def neighbors(grid, cell):
    (row, col) = cell
    result = []

    for row_step, col_step in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        new_row = row + row_step
        new_col = col + col_step

        if 0 <= new_row < len(grid) and 0 <= new_col < len(grid[0]):
            if grid[new_row][new_col] != "#":
                result.append((new_row, new_col))

    return result


def reconstruct_path(came_from, start, goal):
    path = [goal]
    current = goal

    while current != start:
        current = came_from[current]
        path.append(current)

    path.reverse()
    return path
