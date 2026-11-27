from equipment import Laptop

laptop = Laptop("L1", "Dell laptop")
print("Test 1:", laptop.show_info())
print("Test 2:", laptop.lend("Sam"), "|", laptop.show_info())
print("Test 3:", laptop.lend("Alex"), "|", laptop.show_info())

laptop2 = Laptop("L2", "HP laptop")
print("Test 4:", laptop2.lend(""), "|", laptop2.show_info())

print("Test 1:", laptop.show_info())
