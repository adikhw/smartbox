def board_from_string(text):
    if len(text) != 9:
        raise ValueError("Board string must be exactly 9 characters long")
    for char in text:
        if char not in ("X", "O", "."):
            raise ValueError(f"Invalid characters: {char}")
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

            