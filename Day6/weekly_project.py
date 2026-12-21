# students = [
#     {"id": 101, "name": "Ram Sharma", "age": 20, "course": "Python", "marks": 85},
#     {"id": 102, "name": "Sita Thapa", "age": 21, "course": "Python", "marks": 92},
#     {"id": 103, "name": "Hari Karki", "age": 19, "course": "Django", "marks": 45},
#     # list
# ]

# # Main application loop

# while True:
#     print("\n============================================")
#     print("     STUDENT MANAGEMENT SYSTEM")
#     print("===============================================")

#     print("1. Add Students")
#     print("2. View All Students")
#     print("3. Search Student")
#     print("4. Update Student")
#     print("5. Delete Student")
#     print("6. Enter / Update Student Marks")
#     print("7. View Student Result")
#     print("8. View Class Summary")
#     print("9. Exit")

#     print("============================================")

#     choice = input("Enter your choice: ").strip()

#     # Add Student

#     if choice == "1":
#         print("\n ADD NEW STUDENT")

#         # validate student id
#         while True:
#             student_id = input("Enter Student ID: ").strip()
#             if not student_id.isdigit():
#                 print("Invalid ID! Please enter number only!!!")
#                 continue
#             student_id = int(student_id)

#             if student_id <= 0:
#                 print("Student ID must be greater than zero")
#                 continue
#             duplicate = False
#             for student in students:
#                 if student["id"] == student_id:
#                     duplicate = True
#                     break
#             if duplicate:
#                 print("Student ID already exists. Enter another ID ")
#                 continue
#             break

#         # Validate student name

#         while True:
#             name = input("Enter Full Name: ").strip()

#             if name == "":
#                 print("Name cannot be empty")
#                 continue
#             valid_name = True
#             for character in name:
#                 if not (character.isalpha()):
#                     valid_name = False
#                     break
#             if not valid_name:
#                 print("Invalid name!!! Please enter letters only")
#                 continue

#             break

#         # vlaidate age
#         while True:
#             age = input("Enter your age: ").strip()
#             if not age.isdigit():
#                 print("Invalid age! Please enter number only!!!")
#                 continue
#             age = int(age)
#             if age <= 0:
#                 print("Age must be greater than zero")
#                 continue
#             break

#         # vlaidate course
#         while True:
#             course = input("Enter Course: ").strip()
#             # "d1jango"
#             if course == "":
#                 print("Course cannot be empty")
#                 continue
#             valid_course = True

#             for char in course:  # d1ango
#                 if not char.isalpha():
#                     valid_course = False
#                     break
#             if not valid_course:
#                 print(" Invalid course!! Please enter a valid course name!!")
#                 continue
#             break

#         # validate marks
#         while True:
#             marks = input("Enter Marks: ").strip()
#             if not marks.isdigit():
#                 print("Invalid Marks!! Please enter numbers only!!!")
#                 continue
#             marks = int(marks)
#             if marks < 0 or marks > 100:
#                 print("Marks must be between 0 and 100")
#                 continue
#             break

#         # store student infromation
#         new_student = {
#             "id": student_id,
#             "name": name.title(),
#             "age": age,
#             "course": course,
#             "marks": marks,
#             "grade": grade,
#         }
#         students.append(new_student)
#         print("\n Student added successfully!!!!!!")

#     # view all students

#     elif choice == "2":
#         print("\n =================STUDENT RECORDS============")

#         if len(students) == 0:
#             print(" No student records found!!")
#         else:
#             print(f"{'ID':<6}{'Name':<20}{'Age':<6}{'Course':<15}{'Marks':<8}{'Grade'}")
#             for student in students:
#                 marks = student["marks"]
#                 if marks >= 80:
#                     grade = "A"
#                 elif marks >= 70:
#                     grade = "B"
#                 elif marks >= 60:
#                     grade = "C"
#                 else:
#                     grade = "F"

#                 print(
#                     f'{student["id"]: <6}'
#                     f'{student["name"]: <20}'
#                     f'{student["age"]: <8}'
#                     f'{student["course"]: <15}'
#                     f'{student["marks"]: <9}'
#                     f"{grade}"
#                 )
#     elif choice == "9":
#         break


# students = [
#     {"id": 101, "name": "Ram Sharma", "age": 20, "course": "Python", "marks": 85},
#     {"id": 102, "name": "Sita Thapa", "age": 21, "course": "Python", "marks": 92},
#     {"id": 103, "name": "Hari Karki", "age": 19, "course": "Django", "marks": 45},
# ]


# while True:
#     print("\n==========================================")
#     print("       STUDENT MANAGEMENT SYSTEM")
#     print("==========================================\n")
#     print("1. Add Student")
#     print("2. View All Students")
#     print("3. Search Student")
#     print("4. Update Student")
#     print("5. Delete Student")
#     print("6. Enter / Update Student Marks")
#     print("7. View Student Result")
#     print("8. View Class Summary")
#     print("9. Exit")
#     print("\n==========================================")

#     choice = input("Enter your choice: ").strip()

#     # Add Student
#     if choice == "1":
#         print("\nADD NEW STUDENT")

#         while True:
#             while True:
#                 value = input("Enter Student ID: ").strip()
#                 if not value.isdecimal():
#                     print("Invalid input! Please enter whole numbers only.")
#                     continue
#                 value = int(value)
#                 if value < 1:
#                     print("Value must be at least 1.")
#                     continue
#                 student_id = value
#                 break
#             duplicate = False
#             for student in students:
#                 if student["id"] == student_id:
#                     duplicate = True
#                     break
#             if not duplicate:
#                 break
#             print("Student ID already exists. Enter another ID.")

#         while True:
#             value = input("Enter Full Name: ").strip()
#             if value == "":
#                 print("Name cannot be empty.")
#                 continue
#             valid = True
#             for character in value:
#                 if not (character.isalpha() or character == " "):
#                     valid = False
#                     break
#             if not valid:
#                 print("Invalid name! Please use letters and spaces only.")
#                 continue
#             name = value.title()
#             break

#         while True:
#             value = input("Enter Age: ").strip()
#             if not value.isdecimal():
#                 print("Invalid input! Please enter whole numbers only.")
#                 continue
#             value = int(value)
#             if value < 1:
#                 print("Value must be at least 1.")
#                 continue
#             age = value
#             break

#         while True:
#             value = input("Enter Course: ").strip()
#             if value == "":
#                 print("Course cannot be empty.")
#                 continue
#             valid = True
#             for character in value:
#                 if not (character.isalpha() or character == " "):
#                     valid = False
#                     break
#             if not valid:
#                 print("Invalid course! Please use letters and spaces only.")
#                 continue
#             course = value
#             break

#         while True:
#             value = input("Enter Marks: ").strip()
#             if not value.isdecimal():
#                 print("Invalid input! Please enter whole numbers only.")
#                 continue
#             value = int(value)
#             if value < 0:
#                 print("Value must be at least 0.")
#                 continue
#             if value > 100:
#                 print("Value must be between 0 and 100.")
#                 continue
#             marks = value
#             break

#         students.append(
#             {
#                 "id": student_id,
#                 "name": name,
#                 "age": age,
#                 "course": course,
#                 "marks": marks,
#             }
#         )
#         print("\nStudent added successfully!")

#     # View All Students
#     elif choice == "2":
#         if len(students) == 0:
#             print("\nNo student records found.")
#         else:
#             print("\n================ STUDENT RECORDS ================\n")
#             print(f"{'ID':<6}{'Name':<20}{'Age':<6}{'Course':<15}{'Marks':<8}{'Grade'}")
#             for student in students:
#                 marks = student["marks"]
#                 if marks >= 80:
#                     grade = "A"
#                 elif marks >= 70:
#                     grade = "B"
#                 elif marks >= 60:
#                     grade = "C"
#                 elif marks >= 50:
#                     grade = "D"
#                 else:
#                     grade = "F"
#                 print(
#                     f"{student['id']:<6}"
#                     f"{student['name']:<20}"
#                     f"{student['age']:<6}"
#                     f"{student['course']:<15}"
#                     f"{student['marks']:<8}"
#                     f"{grade}"
#                 )
#             print("\n=================================================")

#     # Search Student
#     elif choice == "3":
#         print("\nSEARCH STUDENT")
#         keyword = input("Enter Student ID or Name: ").strip().lower()
#         found = False
#         for student in students:
#             if keyword != "" and (
#                 keyword == str(student["id"]) or keyword in student["name"].lower()
#             ):
#                 found = True
#                 marks = student["marks"]
#                 if marks >= 80:
#                     grade = "A"
#                 elif marks >= 70:
#                     grade = "B"
#                 elif marks >= 60:
#                     grade = "C"
#                 elif marks >= 50:
#                     grade = "D"
#                 else:
#                     grade = "F"
#                 print(f"\nStudent ID : {student['id']}")
#                 print(f"Name       : {student['name']}")
#                 print(f"Age        : {student['age']}")
#                 print(f"Course     : {student['course']}")
#                 print(f"Marks      : {student['marks']}")
#                 print(f"Grade      : {grade}")
#         if not found:
#             print("Student not found.")

#     # Update Student
#     elif choice == "4":
#         print("\nUPDATE STUDENT")
#         while True:
#             value = input("Enter Student ID: ").strip()
#             if not value.isdecimal():
#                 print("Invalid input! Please enter whole numbers only.")
#                 continue
#             value = int(value)
#             if value < 1:
#                 print("Value must be at least 1.")
#                 continue
#             student_id = value
#             break

#         found = None
#         for student in students:
#             if student["id"] == student_id:
#                 found = student
#                 break

#         if found is None:
#             print("Student not found.")
#         else:
#             print("Press Enter to keep the current value.")

#             while True:
#                 value = input(f"Full Name [{found['name']}]: ").strip()
#                 if value == "":
#                     break
#                 valid = True
#                 for character in value:
#                     if not (character.isalpha() or character == " "):
#                         valid = False
#                         break
#                 if not valid:
#                     print("Invalid name! Please use letters and spaces only.")
#                     continue
#                 found["name"] = value.title()
#                 break
#             while True:
#                 value = input(f"Age [{found['age']}]: ").strip()
#                 if value == "":
#                     break
#                 if not value.isdecimal():
#                     print("Invalid input! Please enter whole numbers only.")
#                     continue
#                 value = int(value)
#                 if value < 1:
#                     print("Value must be at least 1.")
#                     continue
#                 found["age"] = value
#                 break
#             while True:
#                 value = input(f"Course [{found['course']}]: ").strip()
#                 if value == "":
#                     break
#                 valid = True
#                 for character in value:
#                     if not (character.isalpha() or character == " "):
#                         valid = False
#                         break
#                 if not valid:
#                     print("Invalid course! Please use letters and spaces only.")
#                     continue
#                 found["course"] = value
#                 break
#             while True:
#                 value = input(f"Marks [{found['marks']}]: ").strip()
#                 if value == "":
#                     break
#                 if not value.isdecimal():
#                     print("Invalid input! Please enter whole numbers only.")
#                     continue
#                 value = int(value)
#                 if value < 0:
#                     print("Value must be at least 0.")
#                     continue
#                 if value > 100:
#                     print("Value must be between 0 and 100.")
#                     continue
#                 found["marks"] = value
#                 break
#             print("\nStudent updated successfully!")

#     # Delete Student
#     elif choice == "5":
#         print("\nDELETE STUDENT")
#         while True:
#             value = input("Enter Student ID: ").strip()
#             if not value.isdecimal():
#                 print("Invalid input! Please enter whole numbers only.")
#                 continue
#             value = int(value)
#             if value < 1:
#                 print("Value must be at least 1.")
#                 continue
#             student_id = value
#             break

#         found = None
#         for student in students:
#             if student["id"] == student_id:
#                 found = student
#                 break

#         if found is None:
#             print("Student not found.")
#         else:
#             student = found
#             marks = student["marks"]
#             if marks >= 80:
#                 grade = "A"
#             elif marks >= 70:
#                 grade = "B"
#             elif marks >= 60:
#                 grade = "C"
#             elif marks >= 50:
#                 grade = "D"
#             else:
#                 grade = "F"
#             print(f"\nStudent ID : {student['id']}")
#             print(f"Name       : {student['name']}")
#             print(f"Age        : {student['age']}")
#             print(f"Course     : {student['course']}")
#             print(f"Marks      : {student['marks']}")
#             print(f"Grade      : {grade}")
#             while True:
#                 answer = (
#                     input("\nAre you sure you want to delete this student? (yes/no): ")
#                     .strip()
#                     .lower()
#                 )
#                 if answer == "yes":
#                     students.remove(found)
#                     print("Student deleted successfully!")
#                     break
#                 if answer == "no":
#                     print("Deletion cancelled.")
#                     break
#                 print("Please type yes or no.")

#     # Enter / Update Marks
#     elif choice == "6":
#         print("\nENTER / UPDATE STUDENT MARKS")
#         while True:
#             value = input("Enter Student ID: ").strip()
#             if not value.isdecimal():
#                 print("Invalid input! Please enter whole numbers only.")
#                 continue
#             value = int(value)
#             if value < 1:
#                 print("Value must be at least 1.")
#                 continue
#             student_id = value
#             break

#         found = None
#         for student in students:
#             if student["id"] == student_id:
#                 found = student
#                 break

#         if found is None:
#             print("Student not found.")
#         else:
#             print(f"Name          : {found['name']}")
#             print(f"Current Marks : {found['marks']}")
#             while True:
#                 value = input("Enter New Marks: ").strip()
#                 if not value.isdecimal():
#                     print("Invalid input! Please enter whole numbers only.")
#                     continue
#                 value = int(value)
#                 if value < 0:
#                     print("Value must be at least 0.")
#                     continue
#                 if value > 100:
#                     print("Value must be between 0 and 100.")
#                     continue
#                 found["marks"] = value
#                 break
#             student = found
#             marks = student["marks"]
#             if marks >= 80:
#                 grade = "A"
#             elif marks >= 70:
#                 grade = "B"
#             elif marks >= 60:
#                 grade = "C"
#             elif marks >= 50:
#                 grade = "D"
#             else:
#                 grade = "F"
#             print(f"Marks updated. Grade: {grade}")

#     # View Student Result
#     elif choice == "7":
#         print("\nVIEW STUDENT RESULT")
#         keyword = input("Enter Student ID or Name: ").strip().lower()
#         found = False
#         for student in students:
#             if keyword != "" and (
#                 keyword == str(student["id"]) or keyword in student["name"].lower()
#             ):
#                 found = True
#                 marks = student["marks"]
#                 if marks >= 80:
#                     grade = "A"
#                 elif marks >= 70:
#                     grade = "B"
#                 elif marks >= 60:
#                     grade = "C"
#                 elif marks >= 50:
#                     grade = "D"
#                 else:
#                     grade = "F"
#                 if marks >= 50:
#                     status = "PASS"
#                 else:
#                     status = "FAIL"
#                 print("\n==========================================")
#                 print("             STUDENT RESULT")
#                 print("==========================================\n")
#                 print(f"Student ID : {student['id']}")
#                 print(f"Name       : {student['name']}")
#                 print(f"Course     : {student['course']}")
#                 print(f"Marks      : {student['marks']}")
#                 print(f"Grade      : {grade}")
#                 print(f"Status     : {status}")
#                 print("\n==========================================")
#         if not found:
#             print("Student not found.")

#     # View Class Summary
#     elif choice == "8":
#         if len(students) == 0:
#             print("\nNo student records found. Class summary is not available.")
#         else:
#             all_marks = []
#             passed = 0
#             grades = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
#             for student in students:
#                 marks = student["marks"]
#                 if marks >= 80:
#                     grade = "A"
#                 elif marks >= 70:
#                     grade = "B"
#                 elif marks >= 60:
#                     grade = "C"
#                 elif marks >= 50:
#                     grade = "D"
#                 else:
#                     grade = "F"
#                 all_marks.append(marks)
#                 grades[grade] += 1
#                 if marks >= 50:
#                     passed += 1

#             total = len(students)

#             print("\n==========================================")
#             print("              CLASS SUMMARY")
#             print("==========================================\n")
#             print(f"Total Students : {total}")
#             print(f"Passed         : {passed}")
#             print(f"Failed         : {total - passed}\n")
#             print(f"Class Average  : {sum(all_marks) / total:.2f}")
#             print(f"Highest Marks  : {max(all_marks)}")
#             print(f"Lowest Marks   : {min(all_marks)}\n")
#             print("Grade Distribution:")
#             for grade, count in grades.items():
#                 print(f"{grade} : {count}")
#             print("\n==========================================")

#     # Exit
#     elif choice == "9":
#         print("\nThank you for using Student Management System!")
#         print("\nApplication closed successfully.")
#         break
#     else:
#         print("Invalid choice! Please enter a number from 1 to 9.")

#     input("\nPress Enter to return to the menu...")

students = [
    {"id": 101, "name": "Ram Sharma", "age": 20, "course": "Python", "marks": 85},
    {"id": 102, "name": "Sita Thapa", "age": 21, "course": "Python", "marks": 92},
    {"id": 103, "name": "Hari Karki", "age": 19, "course": "Django", "marks": 45},
]

while True:
    print("\n==========================================")
    print("       STUDENT MANAGEMENT SYSTEM")
    print("==========================================\n")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Enter / Update Student Marks")
    print("7. View Student Result")
    print("8. View Class Summary")
    print("9. Exit")
    print("\n==========================================")

    choice = input("Enter your choice: ").strip()
    # Add Student
    if choice == "1":
        print("\nAdd Student")

        while True:
            student_id = input("Enter Student ID: ").strip()
            # Validate Student ID is number or not
            if not student_id.isdecimal():
                print("\nEnter Numbers only!!!")
                continue

            student_id = int(student_id)

            # Check if student ID is Zero
            if student_id <= 0:
                print("\nStudent ID must be greater than zero")
                continue

            # Check if Student ID exist or not
            duplicate = False
            for student in students:
                if student["id"] == student_id:
                    duplicate = True
                    break
            if duplicate:
                print("\nStudent ID Already Exists !!!")
                continue
            break

        while True:
            student_name = input("Enter Student Name: ").strip().lower().title()

            # Validate name
            if student_name == "":
                print("Student Name cannot be empty!!!")
                continue

            valid = True

            for char in student_name:
                if not (char.isalpha() or char == " "):
                    valid = False
                    break

            if not valid:
                print("Invalid name! Use letters and spaces only")
                continue
            break

        while True:
            age = input("Enter age: ").strip()

            # Validate age
            if not age.isdecimal():
                print("Enter number only!!!")
                continue

            age = int(age)

            if age <= 0:
                print("Age must be greater than zero")
                continue

            break

        while True:
            course = input("Enter course: ").strip().title()
            if course == "":
                print("Course cannot be empty!!!")
                continue

            flag = False
            for charaters in course:
                if not (charaters.isalpha() or charaters == " "):
                    flag = True
                    break
            if flag:
                print("Course must contain chars only!")
                continue
            break

        while True:
            marks = input("Enter Marks: ").strip()
            if not marks.isdecimal():
                print("Enter number only")
                continue
            marks = int(marks)

            if not 0 <= marks <= 100:
                print("Marks must be between 0-100!!!")
                continue
            break

        new_student = {
            "id": student_id,
            "name": student_name,
            "age": age,
            "course": course,
            "marks": marks,
        }

        students.append(new_student)
        print("Student Added Successfully!!!")

    # Search Student
    elif choice == "2":
        if len(students) == 0:
            print("No student records Found")
        else:
            print("================ STUDENT RECORDS ================")
            print(f"{'ID':<6}{'Name':<20}{'Age':<6}{'Course':<15}{'Marks':<8}{'Grade'}")
            for student in students:
                marks = student["marks"]
                if marks >= 80:
                    grade = "A"
                elif marks >= 70:
                    grade = "B"
                elif marks >= 60:
                    grade = "C"
                elif marks >= 50:
                    grade = "D"
                else:
                    grade = "F"

                print(
                    f"{student['id']:<6}"
                    f"{student['name']:<20}"
                    f"{student['age']:<6}"
                    f"{student['course']:<15}"
                    f"{student['marks']:<8}"
                    f"{grade}"
                )
            print("\n=================================================")

    elif choice == "3":
        print("\nSEARCH STUDENT")
        keyword = input("Enter Student ID or Name: ").strip().lower()
        found = False
        for student in students:
            if keyword != "" and (
                keyword == str(student["id"]) or keyword in student["name"].lower()
            ):
                found = True
                marks = student["marks"]
                if marks >= 80:
                    grade = "A"
                elif marks >= 70:
                    grade = "B"
                elif marks >= 60:
                    grade = "C"
                elif marks >= 50:
                    grade = "D"
                else:
                    grade = "F"
                print(f"\nStudent ID : {student['id']}")
                print(f"Name       : {student['name']}")
                print(f"Age        : {student['age']}")
                print(f"Course     : {student['course']}")
                print(f"Marks      : {student['marks']}")
                print(f"Grade      : {grade}")
        if not found:
            print("Student not found.")

    # Update Student
    elif choice == "4":
        print("\nUPDATE STUDENT")
        while True:
            value = input("Enter Student ID: ").strip()
            if not value.isdecimal():
                print("Invalid input! Please enter whole numbers only.")
                continue
            value = int(value)
            if value < 1:
                print("Value must be at least 1.")
                continue
            student_id = value
            break

        found = None
        for student in students:
            if student["id"] == student_id:
                found = student
                break

        if found is None:
            print("Student not found.")
        else:
            print("Press Enter to keep the current value.")

            while True:
                value = input(f"Full Name [{found['name']}]: ").strip()
                if value == "":
                    break
                valid = True
                for character in value:
                    if not (character.isalpha() or character == " "):
                        valid = False
                        break
                if not valid:
                    print("Invalid name! Please use letters and spaces only.")
                    continue
                found["name"] = value.title()
                break
            while True:
                value = input(f"Age [{found['age']}]: ").strip()
                if value == "":
                    break
                if not value.isdecimal():
                    print("Invalid input! Please enter whole numbers only.")
                    continue
                value = int(value)
                if value < 1:
                    print("Value must be at least 1.")
                    continue
                found["age"] = value
                break
            while True:
                value = input(f"Course [{found['course']}]: ").strip()
                if value == "":
                    break
                valid = True
                for character in value:
                    if not (character.isalpha() or character == " "):
                        valid = False
                        break
                if not valid:
                    print("Invalid course! Please use letters and spaces only.")
                    continue
                found["course"] = value
                break
            while True:
                value = input(f"Marks [{found['marks']}]: ").strip()
                if value == "":
                    break
                if not value.isdecimal():
                    print("Invalid input! Please enter whole numbers only.")
                    continue
                value = int(value)
                if value < 0:
                    print("Value must be at least 0.")
                    continue
                if value > 100:
                    print("Value must be between 0 and 100.")
                    continue
                found["marks"] = value
                break
            print("\nStudent updated successfully!")

    #  Delete Student
    elif choice == "5":
        print("\nDELETE STUDENT")
        while True:
            value = input("Enter Student ID: ").strip()
            if not value.isdecimal():
                print("Invalid input! Please enter whole numbers only.")
                continue
            value = int(value)
            if value < 1:
                print("Value must be at least 1.")
                continue
            student_id = value
            break

        found = None
        for student in students:
            if student["id"] == student_id:
                found = student
                break

        if found is None:
            print("Student not found.")
        else:
            student = found
            marks = student["marks"]
            if marks >= 80:
                grade = "A"
            elif marks >= 70:
                grade = "B"
            elif marks >= 60:
                grade = "C"
            elif marks >= 50:
                grade = "D"
            else:
                grade = "F"
            print(f"\nStudent ID : {student['id']}")
            print(f"Name       : {student['name']}")
            print(f"Age        : {student['age']}")
            print(f"Course     : {student['course']}")
            print(f"Marks      : {student['marks']}")
            print(f"Grade      : {grade}")
            while True:
                answer = (
                    input("\nAre you sure you want to delete this student? (yes/no): ")
                    .strip()
                    .lower()
                )
                if answer == "yes":
                    students.remove(found)
                    print("Student deleted successfully!")
                    break
                if answer == "no":
                    print("Deletion cancelled.")
                    break
                print("Please type yes or no.")

        # Enter / Update Marks
        print("\nENTER / UPDATE STUDENT MARKS")
        while True:
            value = input("Enter Student ID: ").strip()
            if not value.isdecimal():
                print("Invalid input! Please enter whole numbers only.")
                continue
            value = int(value)
            if value < 1:
                print("Value must be at least 1.")
                continue
            student_id = value
            break

        found = None
        for student in students:
            if student["id"] == student_id:
                found = student
                break

        if found is None:
            print("Student not found.")
        else:
            print(f"Name          : {found['name']}")
            print(f"Current Marks : {found['marks']}")
            while True:
                value = input("Enter New Marks: ").strip()
                if not value.isdecimal():
                    print("Invalid input! Please enter whole numbers only.")
                    continue
                value = int(value)
                if value < 0:
                    print("Value must be at least 0.")
                    continue
                if value > 100:
                    print("Value must be between 0 and 100.")
                    continue
                found["marks"] = value
                break
            student = found
            marks = student["marks"]
            if marks >= 80:
                grade = "A"
            elif marks >= 70:
                grade = "B"
            elif marks >= 60:
                grade = "C"
            elif marks >= 50:
                grade = "D"
            else:
                grade = "F"
            print(f"Marks updated. Grade: {grade}")

    # View Student Result
    elif choice == "7":
        print("\nVIEW STUDENT RESULT")
        keyword = input("Enter Student ID or Name: ").strip().lower()
        found = False
        for student in students:
            if keyword != "" and (
                keyword == str(student["id"]) or keyword in student["name"].lower()
            ):
                found = True
                marks = student["marks"]
                if marks >= 80:
                    grade = "A"
                elif marks >= 70:
                    grade = "B"
                elif marks >= 60:
                    grade = "C"
                elif marks >= 50:
                    grade = "D"
                else:
                    grade = "F"
                if marks >= 50:
                    status = "PASS"
                else:
                    status = "FAIL"
                print("\n==========================================")
                print("             STUDENT RESULT")
                print("==========================================\n")
                print(f"Student ID : {student['id']}")
                print(f"Name       : {student['name']}")
                print(f"Course     : {student['course']}")
                print(f"Marks      : {student['marks']}")
                print(f"Grade      : {grade}")
                print(f"Status     : {status}")
                print("\n==========================================")
        if not found:
            print("Student not found.")

    # View Class Summary
    elif choice == "8":
        if len(students) == 0:
            print("\nNo student records found. Class summary is not available.")
        else:
            all_marks = []
            passed = 0
            grades = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
            for student in students:
                marks = student["marks"]
                if marks >= 80:
                    grade = "A"
                elif marks >= 70:
                    grade = "B"
                elif marks >= 60:
                    grade = "C"
                elif marks >= 50:
                    grade = "D"
                else:
                    grade = "F"
                all_marks.append(marks)
                grades[grade] += 1
                if marks >= 50:
                    passed += 1

            total = len(students)

            print("\n==========================================")
            print("              CLASS SUMMARY")
            print("==========================================\n")
            print(f"Total Students : {total}")
            print(f"Passed         : {passed}")
            print(f"Failed         : {total - passed}\n")
            print(f"Class Average  : {sum(all_marks) / total:.2f}")
            print(f"Highest Marks  : {max(all_marks)}")
            print(f"Lowest Marks   : {min(all_marks)}\n")
            print("Grade Distribution:")
            for grade, count in grades.items():
                print(f"{grade} : {count}")
            print("\n==========================================")

    elif choice == "9":
        print("\nThank you for using Student Management System!")
        print("\nApplication closed successfully.")
        break
    else:
        print("Invalid choice! Please enter a number from 1 to 9.")

    input("\nPress Enter to return to the menu...")
