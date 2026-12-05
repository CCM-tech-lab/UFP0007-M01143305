# Test Plan

Test 1: A new item starts free (Normal)

* Input: Create Laptop("L1", "Dell laptop"), then show\_info()
* Expected: L1 - Dell laptop - 5 days - Free
* Actual: Test 1: L1 - Dell laptop - 7 days - Free
* Result: Fail ( shows wrong loan period)( the child class number was not run because i used two different names for the same function)

Test 2: Lending a free item (Normal)

* Input: lend("Sam")
* Expected: Returns True, then shows "Borrowed by Sam"
* Actual: Test 2: True | L1 - Dell laptop - 7 days - Borrowed by Sam
* Result: Pass

Test 3: Lending an item that is already out (Invalid)

* Input: lend("Alex") while Sam has the laptop
* Expected: Returns False, still shows "Borrowed by Sam"
* Actual: Test 3: False | L1 - Dell laptop - 7 days - Borrowed by Sam
* Result: Pass

Test 4: Lending with an empty name (Boundary)

* Input: Create Laptop("L2", "HP laptop"), then lend("")
* Expected: Returns False, item still shows Free
* Actual: Test 4: False | L2 - HP laptop - 7 days - Free
* Result: Pass

Test 1 Retry:

* Fix: renamed days\_given to days\_allowed in the parent class
* Re-run actual: L1 - Dell laptop - 5 days - Free
* Re-run result: Pass

Test 5: A wrong option is refused (Invalid)

* Input: run mainmenu.py, type u
* Expected: Shows OPTION UNAVAILABLE!, then the menu appears again
* Actual: Showed "OPTION Unavailable", then menu appeared again
* Result: Pass

Test 6: Choosing exit stops the program (Normal)

* Input: run mainmenu.py, type x
* Expected: Shows the thank-you message and the program stops
* Actual: Returned "Thank you for visiting" then stops
* Result: Pass

Test 7: Show items lists the stored equipment (Normal)

* Input: run mainmenu.py, type s
* Expected:
L1 - MSI laptop - 5 days - Free
K1 - Starter kit - 10 days - Free
the menu again
* Actual: Menu appeared again, showed nothing else.
* Result: Fail

Test 7 Retry:

* Fix: changed "print('Show items here')" to "show\_items(items)" so it shows items in dictionary.
* Re-run actual: \*\* Items \*\*
L1 - MSI laptop - 5 days - Free
K1 - Starter kit - 10 days - Free
menu again
* Re-run result: Pass

Test 8: Adding an item (Normal)

* Input: a = add item, type l, ID l1, name laptop, then s = show item
* Expected: The new laptop shows in the list
* Actual: l1 - laptop - 5 days - Free
* Result: Pass

Test 9: Adding an ID that already exists (Invalid)

* Input: a = add item, type k, ID K1, name Arduino Kit
* Expected: A message saying the ID is already used, and the original K1 stays in tact.
* Actual: Item added. Replaces Original
* Result: Fail
* Reason: add\_item does not check for an existing ID

Test 9 Retry:

* Fix: added an if check that refuses an ID if its already in the system.
* Re-run actual: Equipment already in use.
* Re-run result: Pass

Test 10: Wrong type (Invalid)

* Input: u, L5, Laptop
* Expected: refuse as the input should be l or k and restart the process.
* Actually: "Type must be l or k."
* Result: Pass

Test 11: Empty ID (Boundary)

* Input: a, l, Enter, Enter
* Expected: ID and Name Required! appears.
* Actually: "ID and Name Required!"
* Result: Pass

Test 12: Loaning a free item (Normal)

* Input: l, ID L1, name Bob, then s
* Expected: Equipment loaned out and shows "Borrowed by Bob"
* Actually: L1 - laptop - 5 days - Borrowed by Bob
* Result: Pass

Test 13: Loaning an item already on loan (Invalid)

* Input: l, ID L1, name Joe
* Expected: Cannot loan: Equipment already on loan.
* Actually: Cannot loan: Equipment already on loan or name missing.
* Result: Pass

Test 14: Returning a loaned item (Normal)

* Input: r, ID L1, then s
* Expected: Equipment returned and L1 shows Free
* Actually: Equipment returned.
* Result: Pass

Test 15: Finding an ID that does not exist (Invalid)

* Input: f, ID Z9
* Expected: Equipment not found should appear.
* Actual: "Equipment not found"
* Result: Pass

Test 16: Updating an item's name (Normal)

* Input: u, ID l1, new name MSI Laptop, then s
* Expected: Equipment updated. appears and L1 shows the new name
* Actual: Equipment updated. appeared and the list showed L1 - MSI Laptop - 5 days - Free
* Result: Pass

Test 17: adding date of loan

* Input: l, ID L1, Name Bob,s
* Expected: Equipment loaned, when you check show items it shows the date of the loan next to the name.
* Actual: "Equipment loaned." \& "L1 - laptop - 5 days - Borrowed by Bobon2026-12-04"
* Result: Pass

Test 18: Items are still there after restarting and don get erased (Normal)

* Input: add L1, exit with x, run again, then s
* Expected: L1 is listed
* Actual: L1 - Laptop - 5 days - Borrowed by Bob on 2026-12-05 was listed
* Result: Pass



