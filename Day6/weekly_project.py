students = [
    {
        "id": 101,
        "name": "Ram Sharma",
        "age": 20,
        "course": "Python",
        "marks": 85
        
    },
    {
        "id": 102,
        "name": "Sita Thapa",
        "age": 21,
        "course": "Python",
        "marks": 92
    },
    {
        "id": 103,
        "name": "Hari Karki",
        "age": 19,
        "course": "Django",
        "marks": 45

    }

    #list 
    
]

# Main application loop

while True:
    print("\n============================================")
    print("     STUDENT MANAGEMENT SYSTEM")
    print("===============================================")

    print("1. Add Students")
    print("2. View All Students")
    print("3. Search Student" )
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Enter / Update Student Marks")
    print("7. View Student Result")
    print("8. View Class Summary")
    print("9. Exit")

    print("============================================")

    choice = input("Enter your choice: ").strip()
    
    #Add Student

    if choice == "1":
        print("\n ADD NEW STUDENT")

        # validate student id
        while True:
            student_id = input("Enter Student ID: ").strip()
            if not student_id.isdigit():
                print("Invalid ID! Please enter number only!!!")
                continue
            student_id = int(student_id)

            if student_id <= 0:
                print("Student ID must be greater than zero")
                continue
            duplicate = False
            for student in students:
                if student["id"] == student_id:
                    duplicate = True
                    break;
            if duplicate:
                print("Student ID already exists. Enter another ID ")
                continue
            break

        # Validate student name

        while True:
            name = input("Enter Full Name: ").strip()

            if name == "":
                print("Name cannot be empty")
                continue
            valid_name = True        
            for character in name:
                if not(character.isalpha()):
                    valid_name = False
                    break
            if not valid_name:
                print( "Invalid name!!! Please enter letters only") 
                continue

            break

        # vlaidate age
        while True:
            age = input("Enter your age: ").strip()
            if not age.isdigit():
                print("Invalid age! Please enter number only!!!")
                continue
            age = int()
            if age<=0:
                print( "Age must be greater than zero")
                continue
            break

        #vlaidate course
        while True: 
            course = input("Enter Course: ").strip()
            #"d1jango"
            if course=="":
                print("Course cannot be empty")
                continue
            valid_course = True
    
            for char in course:# d1ango
                if not char.isalpha():
                    valid_course = False
                    break
            if not valid_course:
                print(" Invalid course!! Please enter a valid course name!!")
                continue
            break

        # validate marks
        while True:
            marks = input("Enter Marks: ").strip()
            if not marks.isdigit():
                print("Invalid Marks!! Please enter numbers only!!!")
                continue
            marks = int(marks)
            if marks <0 or marks >100:
                print( "Marks must be between 0 and 100")
                continue
            break

        # store student infromation
        new_student = {
            "id": student_id,
            "name": name.title(),
            "age" : age,
            "course" : course,
            "marks" : marks,
            "grade": grade

        }
        students.append(new_student)
        print("\n Student added successfully!!!!!!")

    # view all students

    elif choice == "2":
        print("\n =================STUDENT RECORDS============")
        I
        if len(students) == 0 :
            print(" No student records found!!")
        else:
            print(f"{"ID":<6}{"Name":<20}{"Age":<8}{"Course":<15}{"Marks"<9}{"Grade"}" )
            for student in students:
                marks = student["marks"]
                if marks >= 80:
                    grade = "A"
                elif marks >= 70:
                    grade = "B"
                elif marks >=60:
                    grade = "C"
                else:
                    grade = "F"

                 

            
                print(f"{student["id"]: <6}"
                      f"{student["name"]:<20}"
                      f"{student["age"]: <8}"
                      f"{student["course"]:<15}"
                      f"{student["marks"]:<9}"
                      f"{grade}"
                      ) 
                                   
                











        
       



    
