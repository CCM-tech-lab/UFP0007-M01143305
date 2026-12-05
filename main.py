import datetime
from equipment import Laptop, ArduinoKit

FILE_NAME = 'equipment.txt'


# writes every item to the file, one line each: type,ID,name,borrower,date
def save_items(items):
    file = open(FILE_NAME, 'w')

    for item in items.values():
        # commas separate the details, so swap any comma in a name for a space
        name = item.get_name().replace(',', ' ')
        borrower = item.get_borrower().replace(',', ' ')

        line = item.get_type() + ',' + item.get_id() + ',' + name + ',' + borrower + ',' + str(item.get_loan_date())
        file.write(line + '\n')

    file.close()


# reads the file and rebuilds the items, or starts empty if there is no file
def load_items():
    items = {}

    try:
        file = open(FILE_NAME, 'r')
    except FileNotFoundError:
        return items

    for line in file:
        # cut the line into 5 pieces at the commas
        parts = line.strip().split(',')
        item_type = parts[0]
        item_id = parts[1]
        name = parts[2]
        borrower = parts[3]
        loan_date = parts[4]

        # build the right kind of item
        if item_type == 'l':
            item = Laptop(item_id, name)
        else:
            item = ArduinoKit(item_id, name)

        # if someone had it on loan, put the loan back with its date
        if borrower != '':
            item.lend(borrower, datetime.date.fromisoformat(loan_date))

        items[item_id] = item

    file.close()
    return items


# prints every item, or a message if there are none
def show_items(items):
    if len(items) == 0:
        print('No items yet.')
    for item in items.values():
        print(item.show_info())


# asks for the details, checks them, then adds a new item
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


# loans an item to a borrower, if it exists and is free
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


# takes an item back, if it exists and is on loan
def return_item(items):
    equipment_id = input('Equipment ID: ').upper()

    if equipment_id not in items:
        print('Equipment not found.')
        return False

    if items[equipment_id].get_borrower() == '':
        print('That equipment is not on loan.')
        return False

    items[equipment_id].returned()
    print('Equipment returned.')
    return True


# shows one item by its ID
def find_item(items):
    equipment_id = input('Equipment ID: ').upper()

    if equipment_id not in items:
        print('Equipment not found.')
        return False

    print(items[equipment_id].show_info())
    return True


# changes the name of an existing item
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
        print('Name cannot be empty.')
        return False


# prints only the items that are overdue
def show_overdue(items):
    found = False
    for item in items.values():
        if item.is_overdue():
            print(item.show_info())
            found = True
    if not found:
        print('No overdue loans.')


# the main menu: loads the saved items, then repeats until the user exits
def run_menu():
    items = load_items()
    menu_options = ('a', 's', 'l', 'r', 'f', 'u', 'o', 'x')

    while True:
        print()
        print('MENU')
        print('a = add item')
        print('s = show items')
        print('l = loan equipment')
        print('r = return equipment')
        print('f = find equipment')
        print('u = update equipment')
        print('o = show overdue loans')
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
            save_items(items)

        elif user_input == 'l':
            print()
            print('Loan Item')
            loan_item(items)
            save_items(items)

        elif user_input == 'r':
            print()
            print('Return Item')
            return_item(items)
            save_items(items)

        elif user_input == 'f':
            print()
            print('Find Equipment')
            find_item(items)

        elif user_input == 'u':
            print()
            print('Update Equipment')
            update_item(items)
            save_items(items)

        elif user_input == 'o':
            print()
            print('Overdue Loans')
            show_overdue(items)

        elif user_input == 'x':
            print()
            print('Thank you for visiting')
            save_items(items)
            break


run_menu()
