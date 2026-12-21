# students = [
#     {"student_id": 101, "full_name": "Ram Sharma", "age": 20, "marks": 85},
#     {"student_id": 102, "full_name": "Sita Thapa", "age": 21, "marks": 92},
#     {"student_id": 103, "full_name": "Hari Karki", "age": 19, "marks": 45},
#     {"student_id": 104, "full_name": "Gita Rai", "age": 22, "marks": 78},
# ]

# for student in students:
#     name = student["full_name"]
#     print(name)

# for student in students:
#     name = student["full_name"]
#     marks = student["marks"]
#     print(f"{name}: {marks}")

# first_student_age = students[0]["age"]
# print(first_student_age)

# last_student_marks = students[-1]["marks"]
# print(last_student_marks)

# for student in students:
#     student_marks = student["marks"]
#     added_marks = student_marks + 5
#     if added_marks > 100:
#         added_marks = 100

#     student["marks"] = added_marks
#     print(student["marks"])

# for student in students:
#     mark = student["marks"]
#     passed_key = True if mark >= 50 else False  # mark >= 50
#     student["passed"] = passed_key
# print(students)

# for student in students:
#     if student["full_name"] == "Hari Karki":
#         student["marks"] = 60
# print(students[2])

# for student in students:
#     if student["marks"] > 80:
#         print(student)


# count = 0
# for student in students:
#     if student["marks"] >= 50:
#         count = count + 1
# print(f"Student passed: {count}")

# Find the student with the highest marks and print their name.

# for student in students:
#     if max(student["marks"]) == student["marks"]:
#         print(student)

# total = 0
# for student in students:
#     total += student["marks"]

# average = total / len(students)
# print(average)


# all_marks = [student["marks"] for student in students]
# highest = max(all_marks)
# print(highest)
