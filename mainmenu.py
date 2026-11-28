from equipment import Laptop, ArduinoKit

def show_items(items):
    if len(items) == 0:
        print('No items yet.')
    for item in items.values():
        print(item.show_info())
        
def run_menu():
    items = {
        "L1": Laptop("L1", "MSI laptop"),
        "K1": ArduinoKit("K1", "Starter kit"),
        }
    menu_options = ('a', 's', 'x')

    while True:
        print()
        print('** MENU **')
        print('a = add item')
        print('s = show items')
        print('x = exit')

        print()
        user_input = input('Enter an option: ')

        if user_input not in menu_options:
            print()
            print('OPTION UNAVAILABLE!')

        elif user_input == 's':
            print()
            print('** Items **')
            show_items(items)

        elif user_input == 'a':
            print()
            print('** Add Item **')
            print('Add item here')

        elif user_input == 'x':
            print()
            print('** Thank you for visiting **')
            break


run_menu()
