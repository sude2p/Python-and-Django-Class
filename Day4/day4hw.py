# Assignment: Employee Information Management System
# Build a Python program that manages employee information using dictionaries and sets.
# Requirements
# Create a dictionary containing at least three employees.
# Each employee should have:
# Employee ID
# Full name
# Age
# Department
# Salary
# Store employee information using a nested dictionary.
employees_dict = {
    "employee1" : {
        "employee_id" : "1",
        "employee_name" : "Ram",
        "employee_age" : 20,
        "employee_department" : "Network",
        "employee_salary" : 40000
    },
    "employee2" : {
        "employee_id" : "2",
        "employee_name" : "Hari",
        "employee_age" : 22,
        "employee_department" : "Finance",
        "employee_salary" : 30000
    },
    "employee3" : {
        "employee_id" : "3",
        "employee_name" : "Gita",
        "employee_age" : 18,
        "employee_department" : "Management",
        "employee_salary" : 25000
    },
}

print("========== EMPLOYEE DETAILS ==========")
print(employees_dict)

# Display the details of one employee.
print("\n========== EMPLOYEE INFORMATION ==========")
print(f'Name: {employees_dict["employee1"]["employee_name"]}')
print(f'Age: {employees_dict["employee1"]["employee_age"]}')
print(f'Department: {employees_dict["employee1"]["employee_department"]}')
print(f'Salary: {employees_dict["employee1"]["employee_salary"]}')

# Update the salary of an employee.
employees_dict["employee1"]["employee_salary"] = 50000
print(f'\nUpdated Salary: {employees_dict["employee1"]["employee_salary"]}')

# Add a new employee.
employees_dict["employee4"] = {
    "employee_id": "4",
    "employee_name": "Shyam",
    "employee_age": 30,
    "employee_department": "HR",
    "employee_salary": 60000,
}

print(f'\nNew Employee: {employees_dict["employee4"]}')
print(f'\nPhone: {employees_dict["employee4"].get("Phone", "Not Avaliable")}')

# Create a set containing employee email addresses.
print("\n========== EMAIL INFORMATION ==========")
original_emails = [
    "ram@gmail.com",
    "sita@gmail.com",
    "hari@gmail.com",
    "ram@gmail.com",
    "gita@gmail.com",
    "sita@gmail.com",
]
print(f"Orginal Emails: {original_emails}")

# Remove duplicate email addresses using a set.
unique_emails = set(original_emails)
print(f"Unique_emails: {unique_emails}")
print(f"Total Unique Emails: {len(unique_emails)}") 

# Check whether a particular email address exists.
print("\n========== EMAIL CHECKING ==========")
new_emails = "ram@gmail.com"
if new_emails in unique_emails:
    print("Email Already Registered")
else:
    print("Email Not Registered. Please Register The Email")

# Create two sets:
# Employees in the IT department.
# Employees in the HR department.
print("\n========== DEPARTMENT INFORMATION ==========")
IT_employees = {'Ram', 'Hari', 'Kiran'}
HR_employees = {'Sita', 'Gita', 'Kiran'}
print(f"IT Employees: {IT_employees}")
print(f"HR_employees: {HR_employees}")

# Find employees working in both groups.
employees_in_both_groups = IT_employees & HR_employees
print(f"Employees in Both Groups: {employees_in_both_groups}")

# Find employees working only in IT.
only_IT_employees = IT_employees - HR_employees
only_HR_employees = HR_employees - IT_employees

print(f"Only IT Employees: {only_IT_employees}")
print(f"Only IT Employees: {only_HR_employees}")

# Display the total number of unique email addresses using len().
print(f"\nFinal Email Collection: {unique_emails}")
print(f"Total Unique Emails: {len(unique_emails)}")
print("========== PROGRAM COMPLETED ==========")

# Additional challenge
# Use get() when accessing an optional employee field.
print("\n========== ADDITIONAL CHALLENGE ==========")
print(employees_dict["employee1"].get("Sex","Not Defined"))

# Use discard() to safely remove an email.
safely_removed_email = unique_emails.discard("ram@gmail.com")
print(unique_emails)