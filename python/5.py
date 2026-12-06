# Session 5: If Statements with Lists & Dictionaries
# Applying previous sessions (Variables, Strings, Numbers, Operators, Input) with Conditions

# ===================================================
# 1) IF with Lists
# ===================================================

# Checking if an item exists in a list using 'in' and 'not in'
# fruits = ["apple", "banana", "orange", "mango"]

# # Check if item is in the list
# my_fruit = input("Enter a fruit to check: ").lower()

# if my_fruit in fruits:
#     print(my_fruit, "is available in the store!")
# else:
#     print("Sorry,", my_fruit, "is not in the store.")


# ---------------------------------------------------
# Example: Safe item removal (Avoid ValueError!)
# If you try to remove an item that doesn't exist, Python crashes.
# We use 'if' to check first!

# cart = ["apple", "milk", "bread"]
# item_to_remove = input("Enter item to remove from cart: ").lower()

# if item_to_remove in cart:
#     cart.remove(item_to_remove)
#     print(item_to_remove, "has been removed.")
#     print("Updated cart:", cart)
# else:
#     print("Item not found in your cart!")


# # ---------------------------------------------------
# Example: Adding without duplicates
# fav_sports = ["football", "tennis", "basketball"]
# new_sport = input("Enter a new sport: ").lower()

# if new_sport not in fav_sports:
#     fav_sports.append(new_sport)
#     print("Added successfully!")
#     print(fav_sports)
# else:
#     print("You already have this sport in your list!")


# # ---------------------------------------------------
# # Checking if a list is empty or checking length (len)
# todo_list = []

# if len(todo_list) == 0:
#     print("Your to-do list is empty! Enjoy your free time.")
# else:
#     print("You have", len(todo_list), "tasks to do.")


# # # ---------------------------------------------------
# # # Safe indexing with len()
# numbers = [10, 20, 30, 40, 50]
# index = int(input("Enter an index to view (0 to 4): "))

# if index >= 0 and index < len(numbers):
#     print("The value at index", index, "is:", numbers[index])
# else:
#     print("Error: Index out of range!")


# # ===================================================
# # 2) IF with Dictionaries
# # ===================================================

# student = {
#     "name": "Basem",
#     "age": 35,
#     "city": "Cairo",
#     "grade": 85
# }

# # ---------------------------------------------------
# # Check if a KEY exists in dictionary (Avoid KeyError!)
# search_key = input("Enter info you want to check (name, age, city, phone): ").lower()

# if search_key in student:
#     print("Found! ", search_key, ":", student[search_key])
# else:
#     print("Sorry,", search_key, "is not in student data.")


# # ---------------------------------------------------
# # Checking and comparing VALUES inside dictionary
# if student["age"] >= 18:
#     print(student["name"], "is an adult.")
# else:
#     print(student["name"], "is a minor.")

# # Grade check from dictionary
# if student["grade"] >= 90:
#     print("Status: Excellent (A)")
# elif student["grade"] >= 75:
#     print("Status: Very Good (B)")
# elif student["grade"] >= 50:
#     print("Status: Passed")
# else:
#     print("Status: Failed")


# # ---------------------------------------------------
# # Updating or adding data based on condition
# # If student lives in Cairo, offer discount
# if student["city"] == "Cairo":
#     student["discount"] = "20%"
#     print("Eligible for Cairo branch discount!")
# else:
#     student["discount"] = "0%"

# print("Student updated profile:", student)


# # ===================================================
# # 3) Applying Previous Sessions (Combined Projects & Tasks)
# # ===================================================

# # ---------------------------------------------------
# # Task 1: Store Price Checker & Calculator
# # Uses: Dictionary (prices) + if + input + float math

# prices = {
#     "apple": 15,
#     "banana": 10,
#     "orange": 12,
#     "mango": 25
# }

# print("Welcome to Fresh Fruit Market!")
# print("Available items:", list(prices.keys()))

# selected_fruit = input("Which fruit do you want to buy? ").lower()

# if selected_fruit in prices:
#     quantity = int(input("How many kilos do you want? "))
#     if quantity > 0:
#         price_per_kilo = prices[selected_fruit]
#         total = price_per_kilo * quantity
#         print("Price per kilo:", price_per_kilo, "EGP")
#         print("Total cost:", total, "EGP")
        
#         # Bonus: Apply discount if total is over 100
#         if total >= 100:
#             discount = total * 0.10  # 10% discount
#             final_total = total - discount
#             print("You got a 10% discount! (Save:", discount, "EGP)")
#             print("Final total to pay:", final_total, "EGP")
#         else:
#             print("Spend 100 EGP or more to get a 10% discount next time!")
#     else:
#         print("Quantity must be at least 1!")
# else:
#     print("Sorry, we don't sell this fruit today.")


# # ---------------------------------------------------
# # Task 2: User Login System
# # Uses: Dictionary (users & passwords) + if/else + logical operators (and)

users_db = {
    "basem": "pass123",
    "youssef": "admin2024",
    "ali": "cairo99"
}

username = input("Enter username: ").lower()
password = input("Enter password: ")

# Check username first
if username in users_db:
    # Check if password matches
    if users_db[username] == password:
        print("Login successful! Welcome,", username.capitalize())
    else:
        print("Error: Incorrect password!")
else:
    print("Error: Username not found!")


# # ---------------------------------------------------
# # Task 3: VIP Club Guest List Manager
# # Uses: List + if/elif/else + string methods + list methods (append, remove)

# guests = ["basem", "youssef", "samir", "ali"]

# print("\n--- VIP Guest Manager ---")
# action = input("Do you want to (check / add / remove) a guest? ").lower()
# name = input("Enter guest name: ").lower()

# if action == "check":
#     if name in guests:
#         print(name.capitalize(), "is on the VIP list!")
#     else:
#         print(name.capitalize(), "is NOT on the list.")

# elif action == "add":
#     if name in guests:
#         print(name.capitalize(), "is already on the list.")
#     else:
#         guests.append(name)
#         print(name.capitalize(), "has been added to the VIP list!")
#         print("Current list:", guests)

# elif action == "remove":
#     if name in guests:
#         guests.remove(name)
#         print(name.capitalize(), "has been removed.")
#         print("Current list:", guests)
#     else:
#         print("Cannot remove! Name not found in the list.")

# else:
#     print("Invalid action! Choose: check, add, or remove.")

# # End of Session 5
