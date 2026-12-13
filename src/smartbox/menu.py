from smartbox.common import read_int
from smartbox.genetic import run as run_genetic
from smartbox.guess_number import run as run_guess_number
from smartbox.linear_regression import run as run_linear_regression
from smartbox.pathfinder import run as run_pathfinder
from smartbox.tictactoe import run as run_tictactoe


def placeholder_function():
    print("Hello")


def show_menu(items):
    print("===== SMARTBOX =====")
    for number, (title, _) in enumerate(items, start=1):
        print(f"{number}. {title}")
    print("0. Exit")


def run_menu(items):
    while True:
        show_menu(items)
        choice = read_int("Choose: ", 0, len(items))
        if choice == 0:
            print("Bye!")
            return
        _, function = items[choice - 1]
        function()


def get_items():
    return [
        ("Guess the number (binary search bot)", run_guess_number),
        ("Linear regression (learns a line)", run_linear_regression),
        ("Tic-Tac-Toe (Minimax bot)", run_tictactoe),
        ("Genetic algorithm (evolve a sentence)", run_genetic),
        ("Pathfinder (A* on a grid)", run_pathfinder),
    ]
