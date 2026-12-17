
# ==========================================
# Python Foundation
# Day 03 Assignment - Loops
# ==========================================


# Q1. Print numbers from 1 to 100

print("========== Q1. NUMBERS 1 TO 100 ==========")

for i in range(1, 101):
    print(i)


# Q2. Print even numbers between 1 and 50

print("\n========== Q2. EVEN NUMBERS ==========")

for i in range(1, 51):
    if i % 2 == 0:
        print(i)


# Q3. Multiplication table

print("\n========== Q3. MULTIPLICATION TABLE ==========")

n = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")


# Q4. Sum of first N natural numbers

print("\n========== Q4. SUM OF NATURAL NUMBERS ==========")

n = int(input("Enter a number: "))

total = 0

if n < 0:
    print("Enter a non-negative number.")
else:
    for i in range(1, n + 1):
        total += i

    print("Sum:", total)


# Q5. Factorial of a number

print("\n========== Q5. FACTORIAL ==========")

num = int(input("Enter a number: "))

fact = 1

if num < 0:
    print("Factorial is not defined for negative numbers.")
else:
    for i in range(1, num + 1):
        fact *= i

    print("Factorial:", fact)


# Q6. Reverse a number using while loop

print("\n========== Q6. REVERSE A NUMBER ==========")

num = int(input("Enter a number: "))

original = num
reverse = 0

if num < 0:
    print("Enter a non-negative number.")
else:
    while num > 0:
        digit = num % 10
        reverse = reverse * 10 + digit
        num //= 10

    print("Original number:", original)
    print("Reversed number:", reverse)


# Q7. Star pattern

print("\n========== Q7. STAR PATTERN ==========")

rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):
    print("* " * i)


# Q8. Skip multiples of 3 and stop at 17

print("\n========== Q8. BREAK AND CONTINUE ==========")

for i in range(1, 21):

    if i % 3 == 0:
        continue

    if i == 17:
        break

    print(i)


print("\n========== DAY 03 ASSIGNMENT COMPLETED ==========")
