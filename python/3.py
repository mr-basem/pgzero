# # Today Session: List - Set - Tuple - Dictionary
# # Beginner Python Notes

# # Today Session: List - Set - Tuple - Dictionary
# # Beginner Python Notes
# # Most common methods for each data type

# # ---------------------------------------------------
# # 1) List
# # A list is ordered, changeable, and can contain duplicate values.
# # We use [] to create a list.

fruits = ["apple", "banana", "orange"]
print(fruits)
# # myfruit=input("Enter your fav fruit: ")# watermelon
myfruit=input("Enter you fav fruit: ")
fruits.append(myfruit)
print(fruits)
# # print(fruits)
# # fruits.remove()
# # # # Access by index
# # print(fruits[2])
# # print(fruits[1])#banana
# # print(fruits[-1])
# # fruits[0]="mango"
# # print(fruits)
# # # # # Change an item
# # # fruits[1] = "mango"
# # # print(fruits)

# # # # # Common list methods
# # fruits.append("grapes")      # add an item to the end
# # print(fruits)

# # fruits.insert(1, "kiwi")    # add an item at a specific index
# # # print(fruits)

# # fruits.remove("apple")      # remove a specific item
# # print(fruits)

# # fruits.pop()                 # remove the last item
# # print(fruits)

# fruits.clear()               # empty the list
# print(fruits)

# # Example with new list
# numbers = [10, 20, 30, 40]
# print(len(numbers))          # length of the list-
# print(numbers.count(20))    # count how many times a value appears
# numbers.sort()              # sort ascending
# # print(numbers)
# numbers.reverse()           # reverse the order
# # print(numbers)
# numbers2 = numbers.copy()  # copy the list
# print(numbers2)

# # List can have duplicate values
# numbers2 = [1, 2, 2, 3, 4]
# print(numbers2)

# last item - sort - remove a item - insert a item 

# vegetables=["carrot","cucamber","potato","tomato"]
# print(vegetables[-1])
# vegetables.sort()
# vegetables.pop()

# # ---------------------------------------------------
# # 2) Set
# # A set is unordered, unique, and does not allow duplicate values.
# # We use {} to create a set.
# add remove pop clear
# my_set = {4,1, 2, 3, 4, 4}
# print(my_set)

# # Common set methods
# my_set.add(5)               # add one item
# print(my_set)

# my_set.remove(2)            # remove a specific item
# print(my_set)

# my_set.remove(10)          # remove if exists, without error
# print(my_set)

# my_set.pop()                # remove a random item
# print(my_set)

# my_set.clear()              # empty the set
# print(my_set)

# # # # Create a new set
# A = {1, 2, 3}
# B = {3, 4, 5}

# print(A | B)   # union
# print(A & B)   # intersection
# print(A - B)   # difference
# print(B-A)
# print(A ^ B)   # symmetric difference
# print(len(A))  # number of items

# # # A set has no index, so we cannot access by position like list
# # # Example:
# # # print(my_set[0])  # This will give an error

# # # ---------------------------------------------------
# # # 3) Tuple
# # # A tuple is ordered, but it is immutable (cannot be changed after creation).
# # # We use () to create a tuple.

# point = (10, 20,30)
# (10,"d")
# # print(point)
# print(point[0])

# # # Tuple methods
# print(len(point))
# print(point.count(10))
# print(point.index(20))

# # # Tuples can have duplicate values
# numbers_tuple = (1, 2, 2, 3)
# print(numbers_tuple)

# You cannot change a tuple
# point[0] = 15  # This will cause an error

# # # Tuple can also contain multiple types
# mixed = ("Basem", 3, True)
# print(mixed[1])
# mixed[1]= 18
# # print(mixed)

# # ---------------------------------------------------
# # 4) Dictionary
# # A dictionary stores data in key-value pairs.
# # We use {} with : inside.
# varaible = value
# name = basem 
# age = 12
# key - value - item
# student = {
#     "name": "Basem",
#     "age": 35,
#     "city": "Cairo"
# }

# print(student)
# print(student["name"])
# print(student["age"])

# # Common dictionary methods
# student["country"] = "Egypt"     # add a new key-value pair
# print(student)

# student["age"] = 36               # update an existing value
# print(student)

# print(student.keys())             # return all keys
# print(student.values())           # return all values
# print(student.items())            # return key-value pairs

# print(student.get("country","Not found"))      # get a value safely
# print(student.get("phone", "Not found"))

# student.pop("city")              # remove a key
# print(student)

# student.clear()                   # empty the dictionary
# print(student)

# Create a second dictionary
# person = {
#     "first_name": "Youssef",
#     "last_name": "Ali",
#     "country": "Egypt"
# }

# print(person.keys())
# print(person.values())
# print(person.items())

# # ---------------------------------------------------
# # Quick comparison
# # List: ordered, changeable, duplicates allowed, many methods
# # Set: unordered, unique, no duplicates, good for math operations
# # Tuple: ordered, fixed, duplicates allowed, safe and fast
# # Dictionary: key-value pairs, keys unique, stores labeled data

# # Example using all 4
# students_list = ["Basem", "Ali", "Samir"]
# students_set = {"Basem", "Ali", "Basem"}
# coordinates = (30, 40)
# student_data = {
#     "name": "Basem",
#     "age": 35,
#     "city": "Alexandria"
# }

# print(students_list)
# print(students_set)
# print(coordinates)
# print(student_data)

# # ---------------------------------------------------
# # Easy memory trick
# # List = [] -> like a shopping list
# # Set = {} -> like a unique group
# # Tuple = () -> like a fixed record
# # Dictionary = {"key": "value"} -> like a labeled container

# # Most useful methods summary
# List: append, insert, remove, pop, clear, len, count, sort, reverse, copy
# Set: add, remove, discard, pop, clear, union, intersection, difference
# Tuple: len, count, index
# Dictionary: keys, values, items, get, pop, clear, update

# # End of session
