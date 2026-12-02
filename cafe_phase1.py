"""
Campus Café — Phase 1: Menu Board & Receipt Basics
Python Crash Course, Chapters 1–4

Your name: Noor Soror
Date: 12-1-2026

Complete each TODO in order. Run the file after every step!
"""

# ---------------------------------------------------------------
# PART 1 — Chapter 2: Variables, strings, numbers
# ---------------------------------------------------------------
CAFE_NAME = "  campus café  "     # messy on purpose
TAX_RATE = 0.0925

# TODO 1: Make a variable cafe_name that removes the extra spaces from
#         CAFE_NAME and puts it in title case. Print "Welcome to <name>!"
#         using an f-string.

cafe_name = CAFE_NAME.strip()
cafe_name = cafe_name.title()

print(f"Welcome to {cafe_name}")

print(f"Today's tax rate is {100 * TAX_RATE}")

MAX_DAILY_ORDERS = 1000

print(f"We can serve up to {MAX_DAILY_ORDERS} orders a day.")

open_hour, close_hour = 7, 19

print(f"Open {open_hour}:00 to {close_hour}:00 ({close_hour - open_hour} hours)")

# TODO 5: The register sends codes like "item-latte". Use removeprefix()
#         to print just "latte".
raw_code = "item-latte"

print(f"Register code '{raw_code}' -> '{raw_code.removeprefix('item-')}' ")


# ---------------------------------------------------------------
# PART 2 — Chapter 3: Lists
# ---------------------------------------------------------------
menu_items = ["latte", "drip coffee", "bagel", "muffin", "chai tea"]
menu_prices = [4.75, 2.50, 3.25, 3.00, 4.25]   # same order as menu_items


print(f"First item: {menu_items[0].title()}")
print(f"First item: {menu_items[-1].title()}")


menu_items.append("iced tea")
menu_prices.append(3.50)


menu_items.insert(0,"espresso")
menu_prices.insert(0,3.00)



muffinindex = menu_items.index('muffin')
menu_items.remove('muffin')
del menu_prices[muffinindex]


menu_items.pop()
menu_prices.pop()

print("Discontinued: Iced Tea ($3.50)")
print("Menu now has 5 items.")

print(menu_items.sort())
print(menu_items)

# ---------------------------------------------------------------
# PART 3 — Chapter 4: Working with lists
# ---------------------------------------------------------------

print('===== CAMPUS CAFÉ MENU =====')

for i in range(len(menu_items)):
    print(f"{i + 1}. {menu_items[i]:<15} ${menu_prices[i]:>5.2f}")



print(f"Cheapest item price:  ${min(menu_prices)}") 
print(f"Priciest item price: ${max(menu_prices)}")
print(f"Average item price: ${sum(menu_prices) /len(menu_prices)}")



# TODO 14: Use a LIST COMPREHENSION to make prices_with_tax
#          (round each to 2 decimals). Print it.

# TODO 15: Use a SLICE to print today's top 3 picks (the first 3 items).

# TODO 16: Copy menu_items into weekend_menu using a slice, append
#          "pancakes" to weekend_menu only, and print both lists.

# TODO 17: Create a TUPLE named SIZES with "small", "medium", "large"
#          and a tuple STORE_HOURS with "7:00 AM", "7:00 PM". Print them.
#          (Try changing SIZES[0] — what error do you get? Then delete that line.)


# ---------------------------------------------------------------
# PART 4 — Put it together: a receipt
# ---------------------------------------------------------------
order = ["latte", "bagel", "latte"]

# TODO 18: Loop through order. For each item, look up its price
#          (hint: menu_prices[menu_items.index(item)]), print the line,
#          and add it to a running subtotal. Then print the subtotal,
#          tax, and total, each formatted to 2 decimal places.
