# Session 7: for / while Loops with Data Types
# Covers: for loop, while loop, break, continue, if, list, tuple, set, dictionary

# ===================================================
# 1) for Loop with LIST
# ===================================================

# --- App 1: Shopping Cart Total ---
# Loop through items, show each with price, sum up the total

# cart = ["apple", "milk", "bread", "juice"]
# prices = [15, 20, 10, 25]

# print("--- Your Shopping Cart ---")
# total = 0

# for i in range(len(cart)):
#     print(cart[i], "->", prices[i], "EGP")
#     total += prices[i]

# print("Total:", total, "EGP")
# if total >= 50:
#     print("You get a FREE delivery!")
# else:
#     print("Add more items to get free delivery (min 50 EGP).")


# # --- App 2: Grade Report ---
# # Loop through student grades, tell each student their status

# # grades = [88, 45, 72, 95, 60, 30]

# # print("--- Grade Report ---")
# # for grade in grades:
# #     if grade >= 90:
# #         print(grade, "-> Excellent (A)")
# #     elif grade >= 75:
# #         print(grade, "-> Very Good (B)")
# #     elif grade >= 50:
# #         print(grade, "-> Passed (C)")
# #     else:
# #         print(grade, "-> Failed!")


# # ===================================================
# # 2) for Loop with TUPLE
# # ===================================================

# # Tuples are like lists but FIXED (can't change them)
# # Great for storing things that never change:
# # coordinates, RGB colors, days, months, menu items

# # --- App 3: Weekly Menu Planner ---
# # days = ("Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday")
# # meals = ("Koshary", "Grilled Chicken", "Pasta", "Falafel", "Rice & Fish", "Pizza", "BBQ")

# # print("--- This Week's Menu ---")
# # for i in range(len(days)):
# #     print(days[i], "->", meals[i])


# # --- App 4: RGB Color Viewer ---
# # A color is a tuple of (Red, Green, Blue)

# # colors = [
# #     ("Red",   (255, 0, 0)),
# #     ("Green", (0, 255, 0)),
# #     ("Blue",  (0, 0, 255)),
# #     ("White", (255, 255, 255)),
# #     ("Black", (0, 0, 0)),
# # ]

# # print("--- Color Codes ---")
# # for name, rgb in colors:
# #     print(name, "-> R:", rgb[0], " G:", rgb[1], " B:", rgb[2])


# # ===================================================
# # 3) while Loop with SET  <-- while + break + continue
# # ===================================================

# # Sets store UNIQUE items only - no duplicates allowed
# # Great use case: collect names and auto-remove duplicates

# # --- App 5: Visitor Sign-in Desk ---
# # Keep asking for visitor names until receptionist types "done"
# # continue  -> skip if the name is empty (user just pressed Enter)
# # break     -> stop the loop when "done" is typed

# unique_visitors = set()

# print("--- Visitor Sign-in ---")
# print("Type each visitor name and press Enter.")
# print("Type 'done' when finished.\n")

# while True:
#     name = input("Visitor name: ").strip().lower()

#     if name == "":          # Empty input -> skip, ask again
#         print("Name cannot be empty! Try again.")
#         continue

#     if name == "done":      # Receptionist finished -> exit loop
#         break

#     if name in unique_visitors:
#         print(name.capitalize(), "is already signed in! (duplicate ignored)")
#     else:
#         unique_visitors.add(name)
#         print(name.capitalize(), "signed in successfully.")

# print("\n--- End of Day Report ---")
# print("Total unique visitors:", len(unique_visitors))
# for visitor in unique_visitors:
#     print("-", visitor.capitalize())


# --- App 6: Common Languages Finder ---
# Find skills that TWO candidates both know

# candidate_a = {"Python", "SQL", "Excel", "Power BI"}
# candidate_b = {"Python", "Java", "SQL", "Tableau"}

# shared = candidate_a & candidate_b   # Intersection = skills both have

# print("--- Skills Both Candidates Share ---")
# for skill in shared:
#     print("v", skill)


# ===================================================
# 4) for Loop with DICTIONARY
# ===================================================

# Looping through a dictionary gives you keys by default
# Use .items() to get both key AND value together

# --- App 7: Student Report Card ---
# students = {
#     "Basem":   85,
#     "Youssef": 92,
#     "Ali":     60,
#     "Sara":    47,
#     "Nour":    78
# }

# print("--- Student Report Card ---")
# for name, grade in students.items():
#     if grade >= 90:
#         status = "Excellent"
#     elif grade >= 75:
#         status = "Very Good"
#     elif grade >= 50:
#         status = "Passed"
#     else:
#         status = "Failed"
#     print(name, "->", grade, "->", status)


# --- App 8: Store Inventory Manager ---  <-- while + break + continue
# User can keep checking items one by one
# continue  -> skip unknown items (not in inventory)
# break     -> quit when user types "exit"

inventory = {
    "Notebook":  12,
    "Pen":        3,
    "Ruler":      8,
    "Eraser":     1,
    "Pencil":     5,
}

print("--- Inventory Checker ---")
print("Type an item name to check its stock.")
print("Type 'exit' to quit.\n")

while True:
    item = input("Enter item name: ").capitalize()

    if item == "Exit":      # User wants to quit -> stop loop
        print("Goodbye!")
        break

    if item not in inventory:   # Item doesn't exist -> skip
        print(item, "is not in the inventory. Try again.")
        continue

    qty = inventory[item]
    if qty < 5:
        print(item, "| Qty:", qty, "  << LOW STOCK!")
    else:
        print(item, "| Qty:", qty, "  OK")


# ===================================================
# 5) COMBINED Mini Projects
# ===================================================

# --- App 9: Class Attendance + Absent Alert ---
# A list of all students (tuple = fixed class roster)
# A set of who showed up today (no duplicates allowed)

class_roster = ("Ali", "Basem", "Youssef", "Sara", "Nour", "Omar")
present_today = {"Basem", "Sara", "Omar", "Ali"}

print("--- Attendance Report ---")
for student in class_roster:
    if student in present_today:
        print(student, "-> Present")
    else:
        print(student, "-> ABSENT")

absent_count = len(class_roster) - len(present_today)
print("\nTotal absent today:", absent_count)


# --- App 10: Phone Book Search ---
# Dictionary of contacts + loop to search by name

contacts = {
    "Ali":     "010-1234-5678",
    "Basem":   "011-9876-5432",
    "Youssef": "012-5555-0000",
    "Sara":    "015-7777-3333",
}

search = input("Enter a name to search in contacts: ").capitalize()

found = False
for name, phone in contacts.items():
    if name == search:
        print("Found!", name, "->", phone)
        found = True
        break

if found == False:
    print("Sorry,", search, "is not in your contacts.")

# End of Session 7

