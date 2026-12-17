
# ==========================================
# Python Foundation
# Day 02 - Student Grade Calculator
# ==========================================

print("========== STUDENT GRADE CALCULATOR ==========")

name = input("Enter student name: ")

# Take marks in five subjects
subject1 = float(input("Enter marks in Subject 1: "))
subject2 = float(input("Enter marks in Subject 2: "))
subject3 = float(input("Enter marks in Subject 3: "))
subject4 = float(input("Enter marks in Subject 4: "))
subject5 = float(input("Enter marks in Subject 5: "))

# Calculate total and percentage
total = subject1 + subject2 + subject3 + subject4 + subject5
percentage = total / 5

print("\n========== RESULT ==========")

print("Student Name:", name)
print("Total Marks:", total, "/ 500")
print("Percentage:", percentage, "%")

# Check marks validity
if any(mark < 0 or mark > 100 for mark in
       [subject1, subject2, subject3, subject4, subject5]):
    print("Invalid marks entered.")

# Calculate grade
elif percentage >= 90:
    print("Grade: A")
    print("Result: Excellent")

elif percentage >= 80:
    print("Grade: B")
    print("Result: Very Good")

elif percentage >= 70:
    print("Grade: C")
    print("Result: Good")

elif percentage >= 60:
    print("Grade: D")
    print("Result: Average")

elif percentage >= 40:
    print("Grade: E")
    print("Result: Pass")

else:
    print("Grade: F")
    print("Result: Fail")

print("\n========== END OF RESULT ==========")
