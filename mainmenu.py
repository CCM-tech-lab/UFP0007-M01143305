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

def loan_item(items):
    equipment_id = input('Equipment ID: ').upper()
    borrower = input('Loan Applicant Name: ')

    if equipment_id not in items:
        print('Equipment not found.')
        return False

    if items[equipment_id].lend(borrower):
        print('Equipment loaned.')
        return True
    else:
        print('Cannot loan: Equipment already on loan or name missing.')
        return False

def return_item(items):
    equipment_id = input('Equipment ID: ').upper()

    if equipment_id not in items:
        print('Equipment not found.')
        return False

    if items[equipment_id].get_borrower() == '':
        print('That equipment is no longer on loan')
        return False

    items[equipment_id].returned()
    print('Equipment returned.')
    return True

def find_item(items):
    equipment_id = input('Equipment ID: ').upper()

    if equipment_id not in items:
        print('Equipment not found.')
        return False

    print(items[equipment_id].show_info())
    return True

def update_item(items):
    equipment_id = input('Equipment ID: ').upper()

    if equipment_id not in items:
        print('Equipment not found.')
        return False

    new_name = input('New name: ')

    if items[equipment_id].set_name(new_name):
        print('Equipment updated.')
        return True
    else:
        print('Name cant be empty.')
        return False

def run_menu():
    items = {
        "L1": Laptop("L1", "laptop"),
        "K1": ArduinoKit("K1", "kit"),
        }
    menu_options = ('a', 's', 'l', 'r','f', 'u', 'x')

    while True:
        print()
        print('MENU')
        print('a = add item')
        print('s = show items')
        print('l = loan equipment')
        print('r = return equipment')
        print('f = find equipment')
        print('u = update equipment')
        print('x = exit')

        print()
        user_input = input('Enter an option: ')

        if user_input not in menu_options:
            print()
            print('OPTION UNAVAILABLE!')

        elif user_input == 's':
            print()
            print('Items')
            show_items(items)

        elif user_input == 'a':
            print()
            print('Add Item')
            add_item(items)

        elif user_input == 'l':
            print()
            print('Loan Item')
            loan_item(items)

        elif user_input == 'r':
            print()
            print('Return Item')
            return_item(items)

        elif user_input == 'f':
            print()
            print('Find Equipment')
            find_item(items)

        elif user_input == 'u':
            print()
            print('Update Equipment')
            update_item(items)

        elif user_input == 'x':
            print()
            print('Thank you for visiting')
            break
           


run_menu()
