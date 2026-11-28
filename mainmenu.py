def run_menu():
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
            print('Show items here')

        elif user_input == 'a':
            print()
            print('** Add Item **')
            print('Add item here')

        elif user_input == 'x':
            print()
            print('** Thank you for visiting **')
            break


run_menu()
