
# ==========================================
# Day 01 - Python Data Types
# Topic: Understanding Data Types in Python
# ==========================================


# 1. Integer (int)
# Stores whole numbers

age = 23
marks = 85

print("INTEGER:")
print(age)
print(type(age))


# 2. Float (float)
# Stores decimal numbers

cgpa = 7.76
price = 499.99

print("\nFLOAT:")
print(cgpa)
print(type(cgpa))


# 3. String (str)
# Stores text or characters

name = "Anjali"
course = "MCA"

print("\nSTRING:")
print(name)
print(type(name))


# 4. Boolean (bool)
# Stores True or False

is_student = True
is_working = False

print("\nBOOLEAN:")
print(is_student)
print(type(is_student))


# 5. List
# Ordered and mutable (changeable)
# Allows duplicate values

subjects = ["Python", "Java", "DBMS", "Python"]

print("\nLIST:")
print(subjects)
print(type(subjects))

# Updating a list
subjects[1] = "C++"
print("Updated list:", subjects)


# 6. Tuple
# Ordered and immutable (unchangeable)
# Allows duplicate values

colors = ("Red", "Green", "Blue", "Red")

print("\nTUPLE:")
print(colors)
print(type(colors))


# 7. Set
# Unordered collection of unique values
# Does not allow duplicates

numbers = {10, 20, 30, 10, 20}

print("\nSET:")
print(numbers)
print(type(numbers))


# 8. Dictionary (dict)
# Stores data in key-value pairs

student = {
    "name": "Anjali",
    "age": 23,
    "course": "MCA",
    "cgpa": 7.76
}

print("\nDICTIONARY:")
print(student)
print(type(student))

# Accessing dictionary values
print("Student Name:", student["name"])
print("Student CGPA:", student["cgpa"])


# 9. Checking multiple data types

print("\nDATA TYPE CHECKING:")

print(type(100))
print(type(10.5))
print(type("Python"))
print(type(True))
print(type([1, 2, 3]))
print(type((1, 2, 3)))
print(type({1, 2, 3}))
print(type({"name": "Anjali"}))
