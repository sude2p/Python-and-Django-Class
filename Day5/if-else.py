# Conditional Statements:
#example
# marks = 75
# if marks>=90 :
#     print("you passed")
# == 
# != 
# >
#<
#>=
#<=
# age = 20
# print(age==20)
# print(age==18)

# #!=
# password = "nepal@123"
# print(password != "admin@123")
# print(password!= "nepal@123")

# salary = 50000
# print(salary> 30000)
# print(salary < 30000)
# print(salary >= 50000)
# print(salary<=40000)

#== and =

# if statement

# if conditon:

# age = 16
# if age >=18 :
    # print("You are eligible to vote")

# if -else
# marks = 35
# if marks >= 40:
#     print("Result: PASS")
# else :
#     print("Result : Fail")    

# marks = 75
# if marks>=80:
#     print("Grade: A")
# elif marks>=70:
#     print("Grade :B")
# elif marks>=60:
#     print("Grade :C")
# else:
#     print("Fail")     


# # nested if
# username = "admin"
# password = "123456"

# if username == "admin":
#     if password == "12345":
#         print("login successful")
#     else:    
#         print("Incorrect password!!")

# else:
#     print("username incorrect")

# truthly or Falsly

#value   result
#False  False
#None   False
# 0     False
# 0.0   False
# "" False
# [], {}, set()  False
# () false

# 
# students = ["Ram","sita"]
# if students:
#     print("Available")
# else:
#     print("NA")    

# name = ""
# if name != "" :
#     print("Name entered")
# else:
#     print("Name is required") 


# name = ""
# if name.strip():
#     print("Name entered")
# else:  
#     print("Name is required")  

# is None == None

# student_name = None
# if student_name == None:
#     print("Student name is not availabe")

# student_name = None
# if student_name is None:
#     print("Student name is not availabe")

# short-circuit ( or /and)
# age = 15
# if age >=18 and age<60:
#     print("eligible")
# else:
#     print("NOt eligable")    

# is_admin = True
# if is_admin :
#     print("Acess Allowed") 

# def check_second():
#     print("Second condition checked")
#     print("Hello")
#     return True

# print("Example 1 :")

# result = False and check_second()

# print(result)

# print("\n Example 2: ")

# result = True or check_second()


#tertiary condtional expression:
age = 18 
if age >= 18:
    result = "Adult"
else:
    result = "Minor"

print(result)   


age = 20
result = "Adult" if age>=18 else "Minor"
print(result)


number = 7 
result = "Even" if number % 2 == 0 else "odd"
print(result)







