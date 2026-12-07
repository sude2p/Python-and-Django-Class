# Assignment: Employee Salary and Bonus Eligibility System
# Build a Python program that collects employee information and determines salary bonuses.
# Requirements:
# Ask for the employee's full name.
employee_name = input("Enter Full Name: ").strip().lower().title()

# Ask for the employee's age.
employee_age = int(input("Enter Your Age: "))

# Ask for their monthly salary.
employee_monthly_salary = round(float(input("Enter Your Monthly Salary: ")),2)


# Ask for their years of experience.
employee_years_experience = float(input("Enter Your Years Of Experience: "))

# Ask whether they are a permanent employee (yes/no).
employee_status = input("Are you a permanent employee? Enter (Yes/No): " ).strip().lower()
is_adult = "Adult" if employee_age >= 18 else "Minor"
if employee_status == "yes":
    status = "Permanent"
else:
    status = "Temprorary"

# Check whether the employee is eligible for a bonus.

is_eligible = employee_status == "yes"

print(f"Employee Name: {employee_name}")
print(f"Employee Age: {employee_age}")
print(f"Employee Salary: {employee_monthly_salary}")
print(f"Employee Experiece: {employee_years_experience}")
print(f"Employee Status: {status}")

if is_eligible:
    if employee_years_experience >= 5:
        bonus_amount = employee_monthly_salary * 0.2
    elif employee_years_experience >= 2:
        bonus_amount = employee_monthly_salary * 0.1
    elif employee_years_experience < 2:
        bonus_amount = employee_monthly_salary * 0.05
    else:
        bonus_amount = employee_monthly_salary * 0.05
    final_salary = employee_monthly_salary + bonus_amount

else:
    bonus_amount = employee_monthly_salary * 0
    final_salary = employee_monthly_salary + bonus_amount

print(f"Bonus Amount: {bonus_amount}")
print(f"Final Salary: {final_salary}")
print(f"Employee Adult/Minor: {is_adult}")


# is_valid = employee_years_experience >= 0 and employee_monthly_salary >= 0

# if not is_valid:
#     print("Salary and years of experience are cannot be negative.")
# else:
#     age_status = "Adult" if employee_age >= 18 else "Minor"
#     is_permanent = employee_status == "yes"
#     if is_permanent and employee_years_experience >= 5 :
#         bonus_rate = 0.2
#     elif is_permanent and employee_years_experience >= 2 :
#         bonus_rate = 0.1
#     elif is_permanent:
#         bonus_rate = 0.05
#     else:
#         bonus_rate = 0
#     bonus_amount = employee_monthly_salary * bonus_rate
#     final_salary = bonus_amount + employee_monthly_salary
#     print(f"Employee Name: {employee_name}")
#     print(f"Employee Age: {employee_age}")
#     print(f"Employee Salary: {employee_monthly_salary}")
#     print(f"Employee Experiece: {employee_years_experience}")
#     print(f"Bonus Amount: {bonus_amount}")
#     print(f"Final Salary: {final_salary}")
#     print(f"Employee Status: {age_status}")
