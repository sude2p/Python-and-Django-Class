dash = "=" * 25
student_information = [
    {
        "student_id": "101",
        "full_name": "Ram Sharma",
        "age": 20,
        "course_name": "Python",
        "marks": 85,
    },
    {
        "student_id": "102",
        "full_name": "Sita Thapa",
        "age": 21,
        "course_name": "Python",
        "marks": 92,

    },
    {
        "student_id": "103",
        "full_name": "Hari Karki",
        "age": 19,
        "course_name": "Django",
        "marks": 45,
    },
     {
        "student_id": "104",
        "full_name": "Gita Rai ",
        "age": 22,
        "course_name": "Python",
        "marks": 78,
    },
]


print(f"{dash}")
print("STUDENT MANAGEMENT SYSTEM")
print(f"{dash}")


while True:
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Enter / Update Student Marks")
    print("7. View Student Result")
    print("8. View Class Summary")
    print("9. Exit")

    print(f"{dash}")


    choice = int(input("Enter your choice: ").strip())

    if choice == "1":
        while True:
            student_id = input("Enter Student ID: ").strip()
            if not student_id.isdigit():
                print("Please Enter digit only")
                continue
            student_id = int(student_id)
            for student in student_information:
                if student_information["student_id"] == student_id:
                    print("Id Already Exist")
                    break

            full_name = input("Enter Full Name: ").strip().lower().title()
            if not full_name.isalpha():
                print("Please Enter character only")
            age = int(input("Enter Student Age: ").strip())
            course_name = input("Enter Course Name: ").strip().lower().title()
            marks = int(input("Enter Marks: ").strip())


    elif choice == "2":
        if len(student_information) == 0:
            print("No student records found.")
        else:
            print("================ STUDENT RECORDS ================")
            

            print("\n==================================================")


    elif choice == "3":

    elif choice == "4":

    elif choice == "5":

    elif choice == "6":

    elif choice == "7":

    elif choice == "8":
        

    elif choice == "9":
        print("Exiting...")
        break
    else:
        print("\nInvalid choice. Please enter a number from 1 to 9.")
