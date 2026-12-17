
# ==========================================
# Python Foundation
# Day 03 - Nested Loops
# ==========================================


# 1. Basic Nested Loop

print("========== BASIC NESTED LOOP ==========")

for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)


# 2. Square Star Pattern

print("\n========== SQUARE PATTERN ==========")

for i in range(5):
    for j in range(5):
        print("*", end=" ")
    print()


# 3. Right-Angled Triangle Pattern

print("\n========== RIGHT TRIANGLE ==========")

for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()


# 4. Inverted Triangle Pattern

print("\n========== INVERTED TRIANGLE ==========")

for i in range(5, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()


# 5. Number Triangle

print("\n========== NUMBER TRIANGLE ==========")

for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()


# 6. Repeated Number Triangle

print("\n========== REPEATED NUMBER TRIANGLE ==========")

for i in range(1, 6):
    for j in range(i):
        print(i, end=" ")
    print()


# 7. Multiplication Table Grid

print("\n========== MULTIPLICATION GRID ==========")

for i in range(1, 6):
    for j in range(1, 6):
        print(i * j, end="\t")
    print()


# 8. Full Pyramid Pattern

print("\n========== PYRAMID PATTERN ==========")

rows = 5

for i in range(1, rows + 1):
    print(" " * (rows - i), end="")
    print("* " * i)


# ==========================================
# End of Nested Loops
# ==========================================
