
# ==========================================
# Day 01 - Python Type Conversion
# Topic: Converting Data Types
# ==========================================

# 1. Integer to Float

age = 23
age_float = float(age)

print("Integer to Float:")
print(age_float)
print(type(age_float))


# 2. Float to Integer

price = 499.99
price_int = int(price)

print("\nFloat to Integer:")
print(price_int)
print(type(price_int))


# 3. Integer to String

number = 100
number_str = str(number)

print("\nInteger to String:")
print(number_str)
print(type(number_str))


# 4. String to Integer

num = "100"
num_int = int(num)

print("\nString to Integer:")
print(num_int + 50)
print(type(num_int))


# 5. String to Float

marks = "85.5"
marks_float = float(marks)

print("\nString to Float:")
print(marks_float)
print(type(marks_float))


# 6. Integer to Boolean

value = 1
bool_value = bool(value)

print("\nInteger to Boolean:")
print(bool_value)


# 7. List to Tuple

numbers = [10, 20, 30]
numbers_tuple = tuple(numbers)

print("\nList to Tuple:")
print(numbers_tuple)
print(type(numbers_tuple))


# 8. Tuple to List

data = (10, 20, 30)
data_list = list(data)

print("\nTuple to List:")
print(data_list)
print(type(data_list))


# 9. User Input Conversion

user_age = input("\nEnter your age: ")

user_age = int(user_age)

print("Your age is:", user_age)
print(type(user_age))
