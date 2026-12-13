import heapq

from smartbox.common import ask_yes_no, read_int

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


def find_path(grid, start, goal):
    queue = [(manhattan(start, goal), start)]
    best_g = {start: 0}
    came_from = {}
    closed = set()

    while queue:
        (_, cell) = heapq.heappop(queue)

        if cell in closed:
            continue
        closed.add(cell)

        if cell == goal:
            return reconstruct_path(came_from, start, goal)

        for neighbor in neighbors(grid, cell):
            new_g = best_g[cell] + 1
            if neighbor not in best_g or new_g < best_g[neighbor]:
                best_g[neighbor] = new_g
                came_from[neighbor] = cell
                priority = new_g + manhattan(neighbor, goal)
                heapq.heappush(queue, (priority, neighbor))

    return None


def draw_path(grid, path):
    path_cells = set(path)
    result = []

    for row in range(len(grid)):
        new_line = ""
        for col in range(len(grid[row])):
            char = grid[row][col]
            if (row, col) in path_cells and char == ".":
                char = "*"
            new_line = new_line + char
        result.append(new_line)

    return result


def run():
    while True:
        print("Maps:")
        for number, (title, _) in enumerate(MAPS, start=1):
            print(f"{number}. {title}")

        choice = read_int("Choose a map: ", 1, len(MAPS))
        (_, lines) = MAPS[choice - 1]
        (grid, start, goal) = parse_map(lines)

        for line in lines:
            print(line)
        print()

        path = find_path(grid, start, goal)
        if path is None:
            print("No path found.")
        else:
            print(f"Path found: {len(path) - 1} steps.")
            for line in draw_path(grid, path):
                print(line)

        if not ask_yes_no("Try another map? (y/n): "):
            break
