 
# ==========================================
# Day 01 - Python Variables
# Topic: Variables and Naming Rules
# ==========================================

# 1. Creating variables

name = "Anjali"
age = 23
course = "MCA"
cgpa = 7.76

# 2. Printing variables

print("Student Information")
print("Name:", name)
print("Age:", age)
print("Course:", course)
print("CGPA:", cgpa)

# 3. Checking variable types

print("\nVariable Data Types")

print(type(name))
print(type(age))
print(type(course))
print(type(cgpa))

# 4. Updating variable values

age = 24
print("\nUpdated age:", age)

# 5. Multiple variable assignment

a, b, c = 10, 20, 30

print("\nMultiple Assignment")
print("a =", a)
print("b =", b)
print("c =", c)

# 6. Assigning the same value to multiple variables

x = y = z = 100

print("\nSame Value Assignment")
print(x, y, z)

# 7. Variable naming examples

student_name = "Anjali"  # Valid
student_age = 23         # Valid
_marks = 85              # Valid
subject2 = "Python"      # Valid

print("\nNaming Examples")
print(student_name, student_age, _marks, subject2)

# Invalid variable names (examples only):
# 2name = "Anjali"
# student name = "Anjali"
# class = "MCA"
