# age = 18
# if age == 18:
#     print("You are an adult")
# greater than - less than 
# greater than or equal - less than or equal 
# is equal - is't equal
# # Equal to
# print(5 != 5)  # Output: True
# print(5 != 3)  # Output: False

# # Not equal to
# print(5 != 3)  # Output: True

# # Greater than
# print(10 > 5)  # Output: True

# # Less than
# print(3 < 8)  # Output: True

# # Greater than or equal to
# print(10 >= 10)  # Output: True

# # Less than or equal to
# print(5 <= 5)  # Output: True



# age = 22
# if age >= 18:
#     print("You can vote")
# else:
#     print("You cannot vote yet")

# datatypes : string -> text int -> numbers 3 -2 float 3.5 -2.1
# score = 75
# score=int(input("Enter your score: ")) #string to int int()
# score = int(input("Enter your score: "))
# if score >= 90:
#     print("Grade: A")
# elif score >= 80:
#     print("Grade: B")
# elif score >= 70:
#     print("Grade: C")
# elif score >= 60:
#     print("Grade: D")
# else:
#     print("Grade: F")


# age = 15
# has_license = False

# # # AND - both conditions must be true
# if age >= 18 and has_license:
#     print("You can drive")
# else:
#     print("You cannot drive")

# # OR - at least one condition must be true

# age = 32
# if age >= 18 or age < 31:
#     print("Special pricing applies")

# # # NOT - reverses the condition

# has_license = True
# if not has_license:
#     print("You need to get a license")



# # Task Build Calculator by if 

# Movie Rating Checker
# age = int(input("Enter your age: "))
# if age < 13:
#     print("You can watch: G and PG movies")
# elif age < 17:
#     print("You can watch: G, PG, and PG-13 movies")
# else:
#     print("You can watch all movies")

# # Additional check
# is_with_parent = input("Are you with a parent? (yes/no): ")

# if is_with_parent == "yes":
#     print("you should watch with your parent!")
# else:
#     "watch alone"


# age = int(input("Enter your age:"))
# with_parent = input("are you with a parent?:")

# if age>=18 and with_parent:
#     print("you can watch all movies")
# elif age>=18 and not with_parent:
#     print("watch alone")


# Create a program that:
# 1. Asks user for temperature
# 2. Classifies it as:
#    - Cold (below 10°C)
#    - Cool (10-15°C)
#    - Warm (16-25°C)
#    - Hot (above 25°C)
# 3. Gives a recommendation based on the temperature


# # Create a program that:
# # 1. Asks user for first number
# # 2. Asks user for operation (+, -, *, /)
# # 3. Asks user for second number
# # 4. Uses if/elif/else to perform the calculation and print the result
# # 5. BONUS: Prevent division by zero (print an error if the second number is 0)
# # 6. BONUS: Handle invalid operations (print an error if the user enters something other than +, -, *, /)
# First_number = float(input("Enter the first number: "))
# operation = input("Enter the operation (+, -, *, /): ")
# Second_number = float(input("Enter the second number: "))

# if operation == "+":
#     result = First_number + Second_number
#     print("The result is:",result)
# elif operation == "-":
#     result = First_number - Second_number
#     print("The result is:",result)
# elif operation == "*":
#     result = First_number * Second_number
#     print("The result is:",result)
# elif operation == "/":
#     if Second_number == 0:
#         print("Error: Division by zero is not allowed.")
#     else:
#         result = First_number / Second_number
#         print("The result is:",result)
# else:
#     print("Error: Invalid operation. Please enter +, -, *, or /.")        

# # Create a program that:
# # 1. Asks user for a number
# # 2. Checks if the number is:
# #    - Positive
# #    - Negative
# #    - Zero
# # 3. Prints the result
# number = float(input("Enter a number: "))

# if number > 0:
#     print("The number is positive.")
# elif number < 0:
#     print("The number is negative.")
# else:
#     print("The number is zero.")


# # Odd or even
# num = int(input("Enter a number: "))
# if num % 2 == 0:
#     print("The number is even.")
# else:
#     print("The number is odd.")    




