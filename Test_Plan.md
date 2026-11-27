# Test Plan

Test 1: A new item starts free (Normal)
- Input: Create Laptop("L1", "Dell laptop"), then show_info()
- Expected: L1 - Dell laptop - 5 days - Free
- Actual:
- Result:

Test 2: Lending a free item (Normal)
- Input: lend("Sam")
- Expected: Returns True, then shows "Borrowed by Sam"
- Actual:
- Result:

Test 3: Lending an item that is already out (Invalid)
- Input: lend("Alex") while Sam has the laptop
- Expected: Returns False, still shows "Borrowed by Sam"
- Actual:
- Result:

Test 4: Lending with an empty name (Boundary)
- Input: Create Laptop("L2", "HP laptop"), then lend("")
- Expected: Returns False, item still shows Free
- Actual:
- Result: