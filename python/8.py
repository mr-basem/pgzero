# # Session 8: Functions (def)
# # Covers: def, parameters, return, default values, scope, multiple return values

# # ===================================================
# # PART 1 — What is a Function?
# # ===================================================

# # A function is a reusable block of code that you name and can call anytime.
# # Instead of writing the same code again and again -> put it in a function!

# # Think of it like a machine:
# #   - You give it INPUT (parameters)
# #   - It does something
# #   - It gives you OUTPUT (return value)

# # Syntax:
# # def function_name(parameters):
# #     code to run
# #     return result

# # To USE (call) the function:
# # function_name(arguments)


# # ---------------------------------------------------
# # 1.1) Simplest function — no parameters, no return
# # ---------------------------------------------------

# def greet():
#     print("Hello! Welcome to Python.")

# greet()  
# print()       # calling the function
# greet()         # you can call it as many times as you want
# greet()

# # Output:
# # Hello! Welcome to Python.
# # Hello! Welcome to Python.
# # Hello! Welcome to Python.


# # ---------------------------------------------------
# # 1.2) Function with PARAMETERS
# # ---------------------------------------------------

# # Parameters = the inputs the function receives
# # Arguments  = the actual values you pass when calling

# def greet_user(name):
#     print("Hello,", name + "! Welcome.")

# greet_user("Basem")
# greet_user("Youssef")
# greet_user("Sara")

# # Output:
# # Hello, Basem! Welcome.
# # Hello, Youssef! Welcome.
# # Hello, Sara! Welcome.


# # Multiple parameters:
# def introduce(name, age, city):
#     print("My name is", name + ", I am", age, "years old, from", city + ".")

# introduce("Basem", 35, "Cairo")
# introduce("Ali",   22, "Alexandria")


# # Output:
# # My name is Basem, I am 35 years old, from Cairo.
# # My name is Ali, I am 22 years old, from Alexandria.


# # ===================================================
# # PART 2 — return  (send a value BACK)
# # ===================================================

# # return = the function gives you back a result
# # Without return -> function returns None (nothing)
# # With return    -> you can STORE the result in a variable

# # ---------------------------------------------------
# # 2.1) Basic return
# # ---------------------------------------------------

# def add(a, b):
#     result = a + b
#     return result

# total = add(10, 5)
# print("Sum:", total)   
#       # 15
# print("Sum:", add(3, 7))     # you can use return directly in print

# # Output:
# # Sum: 15
# # Sum: 10


# def square(number):
#     return number * number

# print(square(4))    # 16
# print(square(7))    # 49


# # ---------------------------------------------------
# # 2.2) return stops the function immediately
# # ---------------------------------------------------

# def check_age(age):
#     if age < 0:
#         return "Invalid age!"       # stops here if age is negative
#     if age >= 18:
#         return "Adult"
#     else:
#         return "Minor"

# print(check_age(-5))    # Invalid age!
# print(check_age(20))    # Adult
# print(check_age(15))    # Minor


# # ===================================================
# # PART 3 — Default Parameter Values
# # ===================================================

# # You can give a parameter a DEFAULT value.
# # If the caller doesn't pass that argument -> it uses the default.

# def greet(name, language="English"):
#     if language == "Arabic":
#         print("Ahlan,", name + "!")
#     else:
#         print("Hello,", name + "!")

# greet("Basem")                  # uses default -> English
# greet("Youssef", "Arabic")      # overrides default -> Arabic
# greet("Sara", "English")

# # Output:
# # Hello, Basem!
# # Ahlan, Youssef!
# # Hello, Sara!


# # ---------------------------------------------------
# # IMPORTANT: default parameters must come LAST
# # ---------------------------------------------------

# # CORRECT:
# # def order(item, quantity=1):
# #     print("Ordered:", quantity, "x", item)

# # WRONG (Python will give an error!):
# # def order(quantity=1, item):   <- ERROR
# #     pass


# # ===================================================
# # PART 4 — Scope  (where variables live)
# # ===================================================

# # SCOPE = where a variable can be seen and used

# # LOCAL variable  -> created INSIDE a function, only lives there
# # GLOBAL variable -> created OUTSIDE, can be seen everywhere

# # ---------------------------------------------------
# # 4.1) Local scope
# # ---------------------------------------------------

# def calculate():
#     x = 100         # x is LOCAL -> only exists inside this function
#     print("Inside function:", x)

# calculate()
# print(x)            # ERROR! x doesn't exist outside the function

# # Output:
# # Inside function: 100
# # NameError: name 'x' is not defined


# # ---------------------------------------------------
# # 4.2) Global scope
# # ---------------------------------------------------

# store_name = "Basem's Store"    # GLOBAL variable

# def show_store():
#     print("Welcome to", store_name)   # can READ global

# show_store()
# print(store_name)

# # Output:
# # Welcome to Basem's Store
# # Basem's Store


# # ===================================================
# # PART 5 — Multiple Return Values
# # ===================================================

# # Python can return MORE than one value at once!
# # It returns them as a TUPLE

# def min_max(numbers):
#     return min(numbers), max(numbers)

# lowest, highest = min_max([4, 1, 9, 2, 7])
# print("Min:", lowest)     # 1
# print("Max:", highest)    # 9


# # ===================================================
# # PART 6 — Mini Apps  (Putting it all together)
# # ===================================================

# # --- App 1: Grade Calculator ---
# # Function that takes a score and returns the grade and status

# def get_grade(score):
#     if score >= 90:
#         return "A", "Excellent"
#     elif score >= 75:
#         return "B", "Very Good"
#     elif score >= 60:
#         return "C", "Good"
#     elif score >= 50:
#         return "D", "Passed"
#     else:
#         return "F", "Failed"

# students = {
#     "Basem":   88,
#     "Youssef": 95,
#     "Ali":     55,
#     "Sara":    40,
#     "Nour":    73,
# }

# print("\n--- Grade Report ---")
# for name, score in students.items():
#     grade, status = get_grade(score)
#     print(name, "->", score, "-> Grade:", grade, "->", status)


# # --- App 2: Simple ATM ---
# # Functions for deposit, withdraw, check balance

# def show_balance(balance):
#     print("Current Balance:", balance, "EGP")

# def deposit(balance, amount):
#     if amount <= 0:
#         print("Deposit amount must be positive!")
#         return balance              # return unchanged balance
#     balance += amount
#     print("Deposited:", amount, "EGP")
#     return balance

# def withdraw(balance, amount):
#     if amount <= 0:
#         print("Withdrawal amount must be positive!")
#         return balance
#     if amount > balance:
#         print("Insufficient funds!")
#         return balance
#     balance -= amount
#     print("Withdrawn:", amount, "EGP")
#     return balance

# print("\n--- ATM ---")
# my_balance = 500

# show_balance(my_balance)
# my_balance = deposit(my_balance, 200)
# show_balance(my_balance)
# my_balance = withdraw(my_balance, 100)
# show_balance(my_balance)
# my_balance = withdraw(my_balance, 1000)    # should fail
# show_balance(my_balance)

# # End of Session 8

