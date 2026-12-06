# Session 6: for and while Loops
# Covers: for loop, while loop, range(), break, continue, nested loops

# ===================================================
# PART 1 — for LOOP
# ===================================================

# for loop = when you know HOW MANY TIMES to repeat
# It goes through each item in a sequence (list, range, string...)
# and runs the code block once for each item

# Syntax:
# for variable in sequence:
#     code to repeat


# ---------------------------------------------------
# 1.1) for with range()
# ---------------------------------------------------

# range(stop)           -> 0, 1, 2, ... stop-1
# range(start, stop)    -> start, start+1, ... stop-1
# range(start, stop, step) -> jump by step

# # # print("--- Count 1 to 5 ---")
# for i in range(1, 1001):
#     print("malek")

# Output:
# 1
# 2
# 3
# 4
# 5


# print("--- Count DOWN from 10 ---")
# for i in range(10, 0, -1):
#     print(i)
# print("Go!")


# print("--- Even numbers 2 to 10 ---")
# for i in range(0, 11, 2):
#     print(i)


# ---------------------------------------------------
# 1.2) for with a LIST
# ---------------------------------------------------

# fruits = ["apple", "banana", "mango", "orange"]

# for fruit in fruits:
#     print("Good Morning", fruit)

# Output:
# I like apple
# I like banana
# I like mango
# I like orange


# -- Loop with index using range(len(...)) --
# Use this when you need the position (index) of each item

# for i in range(len(fruits)):
#     print(i, "->", fruits[i])

# Output:
# 0 -> apple
# 1 -> banana
# 2 -> mango
# 3 -> orange


# ---------------------------------------------------
# 1.3) for with a STRING
# ---------------------------------------------------

# A string is a sequence of characters -> you can loop through it!

# word = "Python"
# for letter in word:
#     print(letter)

# Output:
# P
# y
# t
# h
# o
# n


# ---------------------------------------------------
# 1.4) for with if  (filter while looping)
# ---------------------------------------------------

# numbers = [5, 12, 3, 18, 7, 20, 9, 14]

# print("Numbers greater than 10:")
# for number in numbers:
#     if number > 10:
#         print("number")


# ---------------------------------------------------
# 1.5) Accumulator Pattern  (sum / count inside loop)
# ---------------------------------------------------

# Very common pattern: start with 0, add inside the loop

scores = [80, 95, 70, 60, 88]

total = 0
for score in scores:
    total = total + score       # same as:  total += score

average = total / len(scores)
print("Total:", total)
print("Average:", average)


# ===================================================
# PART 2 — while LOOP
# ===================================================

# while loop = when you DON'T know how many times to repeat
# It keeps going AS LONG AS the condition is True
# DANGER: if condition never becomes False -> infinite loop!

# Syntax:
# while condition:
#     code to repeat
#     (must change something so condition eventually becomes False!)


# ---------------------------------------------------
# 2.1) Basic while — counter
# ---------------------------------------------------

# count = 1
# while count <= 5:
#     print("Count:", count)
#     count += 1          # <-- IMPORTANT: without this -> infinite loop!

# Output:
# Count: 1
# Count: 2
# Count: 3
# Count: 4
# Count: 5


# ---------------------------------------------------
# 2.2) while with user input (keep asking until valid)
# ---------------------------------------------------

# age = int(input("Enter your age: "))

# while age < 0 or age > 120:
#     print("Invalid age! Must be between 0 and 120.")
#     age = int(input("Try again: "))

# print("Your age is:", age)


# ---------------------------------------------------
# 2.3) while True  +  break  (run forever, stop manually)
# ---------------------------------------------------

# while True  = infinite loop on purpose
# break       = exit the loop immediately, no matter what

# print("--- Simple Calculator ---")
# print("Type 'quit' to stop.\n")

# while True:
#     num = input("Enter a number: ")

#     if num == "quit":
#         print("Bye!")
#         break               # <-- exits the while loop

#     num = float(num)
#     print("Double:", num * 2)


# ---------------------------------------------------
# 2.4) continue  (skip this round, go to next)
# ---------------------------------------------------

# continue = skip the rest of the code in this round
#            and go back to check the condition again

# print("--- Print only ODD numbers from 1 to 10 ---")
# for i in range(1, 11):
#     if i % 2 == 0:      # if the number is even...
#         continue        # ...skip it, go to next i
#     print(i)

# Output: 1, 3, 5, 7, 9


# Same idea with while:
# i = 0
# while i < 10:
#     i += 1
#     if i % 2 == 0:
#         continue        # skip even numbers
#     print(i)


# ---------------------------------------------------
# 2.5) break vs continue — side by side
# ---------------------------------------------------

#  break    -> STOP the whole loop
#  continue -> SKIP this round, keep looping

# Example — searching a list:
# names = ["Ali", "Basem", "Sara", "Omar", "Nour"]

# for name in names:
#     if name == "Sara":
#         print("Found Sara!")
#         break           # stop looping, no need to continue
#     print("Not Sara:", name)

# Output:
# Not Sara: Ali
# Not Sara: Basem
# Found Sara!


# ---------------------------------------------------
# 2.6) Nested loops  (loop inside a loop)
# ---------------------------------------------------

# The inner loop runs COMPLETELY for each step of the outer loop

# Multiplication table (3 x 3):
# for i in range(1, 4):
#     for j in range(1, 4):
#         print(i, "x", j, "=", i * j)
#     print("---")

# Output:
# 1 x 1 = 1
# 1 x 2 = 2
# 1 x 3 = 3
# ---
# 2 x 1 = 2
# ... etc


# ===================================================
# PART 3 — for vs while  (when to use which?)
# ===================================================

# USE for when:
#   - You loop over a list, tuple, set, dictionary, string
#   - You know exactly how many times (range)
#   - Cleaner and shorter code

# USE while when:
#   - You keep asking until the user gives valid input
#   - You don't know how many rounds in advance
#   - You need "run forever until something happens" (while True + break)


# ===================================================
# PART 4 — Mini Apps  (Putting it all together)
# ===================================================

# --- App A: Number Guessing Game (while + break + continue) ---

# import random
# secret = random.randint(1, 10)
# attempts = 0

# print("--- Number Guessing Game ---")
# print("I picked a number between 1 and 10. Can you guess it?")

# while True:
#     guess = input("Your guess: ")

#     if not guess.isdigit():     # not a number -> skip this round
#         print("Please enter a valid number!")
#         continue

#     guess = int(guess)
#     attempts += 1

#     if guess < secret:
#         print("Too low! Try higher.")
#     elif guess > secret:
#         print("Too high! Try lower.")
#     else:
#         print("Correct! You got it in", attempts, "attempts.")
#         break                   # correct guess -> stop the game


# --- App B: Times Table Printer (for + range + nested) ---

# num = int(input("Enter a number to print its times table: "))

# print("--- Times Table for", num, "---")
# for i in range(1, 11):
#     print(num, "x", i, "=", num * i)


# --- App C: Password Validator (while + counter + break) ---

# correct_password = "python2024"
# max_tries = 3
# attempts = 0

# print("--- Login ---")

# while attempts < max_tries:
#     password = input("Enter password: ")
#     attempts += 1

#     if password == correct_password:
#         print("Access granted! Welcome.")
#         break
#     else:
#         remaining = max_tries - attempts
#         if remaining > 0:
#             print("Wrong password!", remaining, "attempt(s) left.")
#         else:
#             print("Account locked! Too many failed attempts.")

# End of Session 6

