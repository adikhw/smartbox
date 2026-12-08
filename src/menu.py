from common import read_int

def show_menu(items):
    print("===== SMARTBOX =====")
    number = 1 
    for title, function in items:
        print(f"{number}. {title}")
        number = number + 1 

    print("0. Exit")


def run_menu(items):
    while True:
        show_menu(items)
        choice = read_int("Choose: ", 0, len(items))
        if choice == 0:
            print("Bye!")
            return 
        title, function = items[choice - 1]
        function()