# Homework: Employee Attendance Management System
# Objective: Build a Python program that uses loops and collections to process employee attendance.
# Requirements
# Store at least five employee names in a list.
# employee_names = ["ram", "shyam", "sita", "laxman", "hari"]

# Store their attendance statuses in a second list.
# attendance_status = ["Present", "Present", "Absent", "Present" ,"Present"]

# # Use zip() to display each employee with their attendance status.
# for name, status in zip(employee_names, attendance_status):
#     print(name, status)

# Use enumerate() to number the employee records.
# for number, name in enumerate(employee_names, start=1):
#     print(number,name)


# Count the number of employees present.
# count_present = 0
# count_absent = 0
# for name, status in zip(employee_names, attendance_status):
#     if status == "Present":
#         count_present += 1
#     else:
#         count_absent +=1
# print(f"Present Employee: {count_present}")
# print(f"Absent Employee: {count_absent}")

# Count the number of employees absent.
# Calculate the attendance percentage.
# attendance_percentage = count_present/len(employee_names)*100
# print(attendance_percentage)

# Use continue to skip absent employees when displaying present employees.
# for name, status in zip(employee_names, attendance_status):
#     if status == "Absent":
#         continue
#     print(name,status)

# Use while to display a simplemenu until the user exits.
# users = ["ram", "shyam", "sita", "laxman", "hari"]
# user_search = "sita"

# while True:
#     if user_search in users:
#         print(f"User Found:{user_search}")
#     else:
#         print("User not found")
#     break

# i = 0
# while i < len(users):
#     if users[i] == user_search:
#         print(f"User Found: {user_search}")
#         break
#     i += 1
# else:
#     print("User not found")


users = ["ram", "shyam", "sita", "laxman", "hari"]

while True:
    print("\nUser Menu")
    print("1. Show all users")
    print("2. Search for a user")
    print("3. Exit")

    choice = int(input("Choose number: "))

    if choice == 1:
        for user in users:
            print(user)

    elif choice == 2:
        user_search = input("Enter the user for search: ").lower()
        if user_search in users:
            print("User Found")
        else:
            print("User not found")
    elif choice == 3:
        print("Exiting...")
        break
    else:
        print("Invalid Choice. Please enter 1 or 2 or 3")

# Use break to exit the menu.
# Attendance percentage formula:

# AttendancePercentage= (PresentEmployees/TotalEmployees ) * 100