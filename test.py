# collect employee information

name = input("Enter employee name: ").strip()
age = int(input("Enter employee age: "))
salary = float(input(" Enter monthly salary: "))
experience = float(input("Enter years of experience of employee: "))

employment_type = input("Is employee permanent?(yes/no): ").strip().lower()

is_permanent = employment_type == "yes"
employment_status = "Permanent" if is_permanent else "Temporary"
age_status = "Adult" if age>=18 else "Minor"

print("\n---------------EMPLOYEE DEATILS----------------")

print("Name: ", name)
print("Age: ", age)
print(f"Age status: {age_status}")
print("Monthly Salary: ", salary)
print("Experience: ", experience)
print("Permanent Employee:", is_permanent)
print("Employment Status: ", employment_status)



# validate salary and years and experience

if salary < 0 or experience<0 :
    print("\n Invalid salary or experience ")
elif ((age_status=="Adult")and is_permanent): 
    # calaulate bounus
    if is_permanent and experience>=5 :
        bonus_percentage = 20  
    elif is_permanent and experience>=2 :
        bonus_percentage = 10
    elif is_permanent and experience<2 :
        bonus_percentage = 5
    else:
        bonus_percentage = 0





bonus_amount = salary  * (bonus_percentage/100)
# calulate final salary:
final_salary = salary + bonus_amount

print("\n ----------------Salary Details---------")
print("Bonus Amount: ", bonus_amount)
print("Final Monthly Salary: ", final_salary)
    




# bonus calculation



# caluclate salary


