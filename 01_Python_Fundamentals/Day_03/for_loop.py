
# ==========================================
# Python Foundation
# Day 03 - For Loop
# ==========================================


# 1. Basic For Loop
# Print numbers from 1 to 5

print("========== BASIC FOR LOOP ==========")

for i in range(1, 6):
    print(i)


# 2. Print a Name Multiple Times

print("\n========== PRINT NAME ==========")

for i in range(5):
    print("Python Developer")


# 3. Using range(stop)

print("\n========== RANGE WITH STOP ==========")

for i in range(5):
    print(i)


# 4. Using range(start, stop)

print("\n========== RANGE WITH START AND STOP ==========")

for i in range(1, 11):
    print(i)


# 5. Using range(start, stop, step)

print("\n========== RANGE WITH STEP ==========")

for i in range(2, 21, 2):
    print(i)


# 6. Print Even Numbers from 1 to 50

print("\n========== EVEN NUMBERS ==========")

for i in range(1, 51):
    if i % 2 == 0:
        print(i)


# 7. Print Odd Numbers from 1 to 50

print("\n========== ODD NUMBERS ==========")

for i in range(1, 51):
    if i % 2 != 0:
        print(i)


# 8. Multiplication Table

print("\n========== MULTIPLICATION TABLE ==========")

num = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")


# 9. Sum of First 10 Natural Numbers

print("\n========== SUM OF NATURAL NUMBERS ==========")

total = 0

for i in range(1, 11):
    total += i

print("Sum:", total)


# 10. Factorial of a Number

print("\n========== FACTORIAL ==========")

number = int(input("Enter a number: "))

factorial = 1

if number < 0:
    print("Factorial is not defined for negative numbers.")
else:
    for i in range(1, number + 1):
        factorial *= i

    print("Factorial:", factorial)


# 11. Iterate Through a String

print("\n========== STRING ITERATION ==========")

name = "Python"

for character in name:
    print(character)


# 12. Iterate Through a List

print("\n========== LIST ITERATION ==========")

languages = ["Python", "Java", "JavaScript", "C++"]

for language in languages:
    print(language)


# 13. Reverse Counting

print("\n========== REVERSE COUNTING ==========")

for i in range(10, 0, -1):
    print(i)

print("Happy Learning!")


# ==========================================
# End of For Loop Practice
# ==========================================
