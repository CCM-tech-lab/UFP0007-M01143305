# Test Plan

Test 1: A new item starts free (Normal)
- Input: Create Laptop("L1", "Dell laptop"), then show_info()
- Expected: L1 - Dell laptop - 5 days - Free
- Actual: Test 1: L1 - Dell laptop - 7 days - Free
- Result: Fail ( shows wrong loan period)( the child class number was not run because i used two different names for the same function)

Test 2: Lending a free item (Normal)
- Input: lend("Sam")
- Expected: Returns True, then shows "Borrowed by Sam"
- Actual: Test 2: True | L1 - Dell laptop - 7 days - Borrowed by Sam
- Result: Pass

Test 3: Lending an item that is already out (Invalid)
- Input: lend("Alex") while Sam has the laptop
- Expected: Returns False, still shows "Borrowed by Sam"
- Actual: Test 3: False | L1 - Dell laptop - 7 days - Borrowed by Sam
- Result: Pass

Test 4: Lending with an empty name (Boundary)
- Input: Create Laptop("L2", "HP laptop"), then lend("")
- Expected: Returns False, item still shows Free
- Actual: Test 4: False | L2 - HP laptop - 7 days - Free
- Result: Pass

Test 1 Retry:
- Fix: renamed days_given to days_allowed in the parent class
- Re-run actual: L1 - Dell laptop - 5 days - Free
- Re-run result: Pass

Test 5: A wrong option is refused (Invalid)
- Input: run mainmenu.py, type u
- Expected: Shows OPTION UNAVAILABLE!, then the menu appears again
- Actual: Showed "OPTION Unavailable", then menu appeared again
- Result: Pass

Test 6: Choosing exit stops the program (Normal)
- Input: run mainmenu.py, type x
- Expected: Shows the thank-you message and the program stops
- Actual: Returned "Thank you for visiting" then stops
- Result: Pass