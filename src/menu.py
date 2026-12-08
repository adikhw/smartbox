def show_menu(items):
    print("===== SMARTBOX =====")
    number = 1 
    for title, function in items:
        print(f"{number}. {title}")
        number = number + 1 

    print("0. Exit")