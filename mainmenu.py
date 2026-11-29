from equipment import Laptop, ArduinoKit

def show_items(items):
    if len(items) == 0:
        print('No items yet.')
    for item in items.values():
        print(item.show_info())

def add_item(items):
    equipment_type = input('Type (l = laptop, k = Arduino kit): ')
    equipment_id = input('Equipment ID: ').upper()
    equipment_name = input('Equipment Name: ')

    if equipment_type not in ('l', 'k'):
        print('Type must be l or k.')
        return False

    if equipment_id == '' or equipment_name == '':
        print('ID and Name Required!')
        return False

    if equipment_id in items:
        print('Equipment already Registered')
        return False

    if equipment_type == 'l':
        items[equipment_id] = Laptop(equipment_id, equipment_name)

    elif equipment_type == 'k':
        items[equipment_id] = ArduinoKit(equipment_id, equipment_name)

    print('Item added.')
    return True


def run_menu():
    items = {
        "L1": Laptop("L1", "laptop"),
        "K1": ArduinoKit("K1", "kit"),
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
            add_item(items)

        elif user_input == 'x':
            print()
            print('** Thank you for visiting **')
            break


run_menu()
