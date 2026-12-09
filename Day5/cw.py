# # Objective
# # Build a Python program that collects student information and determines whether the student is eligible for an examination, calculates their grade, and displays the result.
# # Requirements
# # The program should:
# # Ask for the student's name.
# raw_name = input("Enter your name: ")
# name = raw_name.strip().lower().title()

# # Ask for the student's age.
# raw_age = input("Enter your age: ")
# age = int(raw_age)

# # Ask for examination marks.
# raw_marks = input("Enter your marks: ")
# marks = round(float(raw_marks),1)

# # Ask whether the student has paid the examination fee.
# raw_paid_fee = input("Have you paid your Examination fee? Type yes/no(yes/no)")
# paid_fee = raw_paid_fee.strip().lower()

# # Check whether the student is eligible for the examination.(age should be above 18 and should pay fees)

# if age > 18 and paid_fee == "yes":
#     age_status = "Adult"
#     check_eligibility = True
#     eligibility = "Eligible"
# else:
#     check_eligibility = False
#     eligibility = "Not Eligible"
#     age_status = "Minor"
#     print("You must be above 18 to attend the exam")

# print(f"Name: {name}")
# print(f"Age: {age}")
# print(f"Age Status: {age_status}")
# print(f"Marks: {marks}")


# # If eligible, determine their grade.


# if eligibility and marks >= 80:
#     grade = "A"
# elif eligibility and marks >= 70:
#     grade = "B"
# elif eligibility and marks >= 60:
#     grade = "C"
# elif eligibility and marks >= 40:
#     grade = "D"
# else:
#     grade = "Fail"
# result = "Pass" if marks >= 40 else "Fail"

# print(f"Examination Eligibility: {eligibility}")
# print(f"Grade: {grade}")
# print(f"Result: {result}")


# # If not eligible, display the reason.
# # Use comparison operators, logical operators, and conditional statements.
# # Use a ternary expression to display whether the student is an adult or minor.
# student = "Adult" if age > 18 else "Minor"


# Second test case
# Input:
# Enter student name: Sita
# student_name = input("Enter Student Name: ")
# name = student_name.strip().lower().title()

# # Enter student age: 17
# student_age = input("Enter Student Age: ")
# age = int(student_age)

# # Enter examination marks: 75
# student_marks = input("Enter Student Marks: ")
# marks = round(float(student_marks),2)

# # Has the examination fee been paid? (yes/no): no
# paid_fee = input("Have you paid your Examination fee? Type yes/no(yes/no): ")
# fee = paid_fee.strip().lower()
# is_eligible = age > 18 and fee

# if is_eligible:
#     print("Examination Eligibility: Eligible")
# else:
#     print("Examination Eligibility: Not Eligible")
#     print("Reason: Student must be at least 18 years old.")
#     print("Reason: Examination fee has not been paid.")


# if age > 18:
#     print("Examination Eligibility: Eligible")
# else:
#     print("Examination Eligibility: Not Eligible")
#     print("Reason: Student must be at least 18 years old.")
#     print("Reason: Examination fee has not been paid.")


# Objective
# Build a Python program that collects student information and determines whether the student is eligible for an examination, calculates their grade, and displays the result.
# Requirements
# The program should:
# Ask for the student's name.
print("""================================
  STUDENT ELIGIBILITY SYSTEM
================================""")

raw_name = input("Enter your name: ")
name = raw_name.strip().lower().title()

# Ask for the student's age.
raw_age = input("Enter your age: ")
age = int(raw_age)

# Ask for examination marks.
raw_marks = input("Enter your marks: ")
marks = round(float(raw_marks),2)

# Ask whether the student has paid the examination fee.
raw_paid_fee = input("Have you paid your Examination fee? Type yes/no(yes/no)")
paid_fee = raw_paid_fee.strip().lower() == "yes" # true

is_adult = age >= 18 # false
age_status = "Adult" if age >= 18 else "Minor"
is_eligible = age >= 18 and paid_fee # false

print(" ---------- STUDENT DETAILS ----------")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Age Status: {age_status}")
print(f"Marks: {marks}")

if is_eligible:
    if marks >= 80:
        grade = "A"
    elif marks >= 70:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    elif marks >= 40:
        grade = "D"
    else:
        grade = "F"
    result = "PASS" if marks >= 40 else "FAIL"
    print(f"\nExamination Eligibility: Eligible")
    print(f"Grade: {grade}")
    print(f"Result: {result}")
else:
    print("Examination Eligibility: Not Eligible")
    if not is_adult:
        print("Reason: Student must be at least 18 years old.")
    if not paid_fee:
        print("Reason: Examination fee has not been paid.")

print("""
================================
PROGRAM COMPLETED
================================""")
