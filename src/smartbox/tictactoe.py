from smartbox.common import ask_yes_no, read_int

# fmt: off
LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
    (0, 4, 8), (2, 4, 6),             # diagonals
]
# fmt: on


def board_from_string(text):
    text = text.upper()
    if len(text) != 9:
        raise ValueError("Board string must be exactly 9 characters long")
    for char in text:
        if char not in ("X", "O", "."):
            raise ValueError(f"Invalid character: {char}")
    return list(text)


def format_board(board):
    lines = []
    for r in range(3):
        cells = []
        for c in range(3):
            index = r * 3 + c
            if board[index] == ".":
                cells.append(str(index + 1))
            else:
                cells.append(board[index])
        lines.append(f" {cells[0]} | {cells[1]} | {cells[2]}")
    return "\n---+---+---\n".join(lines)


def winner(board):
    for a, b, c in LINES:
        if board[a] == board[b] == board[c] and board[a] != ".":
            return board[a]
    return None


def available_moves(board):
    result = []
    for index in range(9):
        if board[index] == ".":
            result.append(index)
    return result


def minimax(board, bot, human, bot_turn, depth):
    result = winner(board)
    if result == bot:
        return 10 - depth
    if result == human:
        return depth - 10

    moves = available_moves(board)
    if not moves:
        return 0

    if bot_turn:
        best_score = -1000
        for m in moves:
            board_copy = board[:]
            board_copy[m] = bot
            score = minimax(board_copy, bot, human, False, depth + 1)
            best_score = max(best_score, score)
        return best_score
    else:
        best_score = 1000
        for m in moves:
            board_copy = board[:]
            board_copy[m] = human
            score = minimax(board_copy, bot, human, True, depth + 1)
            best_score = min(best_score, score)
        return best_score


def find_best_move(board, bot, human):
    moves = available_moves(board)
    if not moves:
        return None

    best_score = -1000
    best_move = None

    for m in moves:
        board_copy = board[:]
        board_copy[m] = bot
        score = minimax(board_copy, bot, human, False, 1)

        if score > best_score:
            best_score = score
            best_move = m
    return best_move


def run():
    while True:
        if ask_yes_no("Do you want to go first? (y/n): "):
            human = "X"
            bot = "O"
            human_turn = True
        else:
            human = "O"
            bot = "X"
            human_turn = False
        board = ["."] * 9

        while True:
            print(format_board(board))
            if winner(board) is not None or not available_moves(board):
                break

            if human_turn:
                while True:
                    index = read_int("Your move (1-9): ", 1, 9) - 1
                    if board[index] == ".":
                        break
                    print("That square is taken")
                board[index] = human
            else:
                index = find_best_move(board, bot, human)
                print(f"Bot plays {index + 1}")
                board[index] = bot

            human_turn = not human_turn

        win = winner(board)
        if win == human:
            print("You win!")
        elif win == bot:
            print("Bot wins!")
        else:
            print("Draw!")

        if not ask_yes_no("Play again? (y/n): "):
            break
