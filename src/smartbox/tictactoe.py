def board_from_string(text):
    if len(text) != 9:
        raise ValueError("Board string must be exactly 9 characters long")
    for char in text:
        if char not in ("X", "O", "."):
            raise ValueError(f"Invalid characters: {char}")
    return list(text)

