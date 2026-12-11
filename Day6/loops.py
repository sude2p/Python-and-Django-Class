# students = ["ram", "sita","hari","gita","shyam"]
# for student in students:
#     print(student)


# student = {"name": "Ram", "age": 22, "city": "kathmandu"}
# for key, value in student.items():
#     print(key,value)

# range()

# range(stop), # range(start, stop), # range(start, stop, step)

# total 

# numbers = [10, 20,30,40]
# total = 0 
# for number in numbers :
#     total = total + number
# print("Total : ", total)

# enumerate()

# students = [ "ram", "sita", " hari"]
# for index, student in enumerate(students, start=2):
#     print(index , student)
# zip()


# students = [ "ram", "sita", " hari"]
# marks = [ 80,45, 72]

# for student, mark in zip(students, marks):
#     print(student, mark)

# students = [ "ram", "sita", " hari"]
# marks = [ 80,45, 72]

# for student, mark in zip(students, marks):
#     if mark >=50:
#         print( student, "Passed")
#     else:
#         print(student, "Failed")
# 
# 
# while()
# password
# 
# correct_passord = "python123"

# attempts = 0
# max_attempts = 3

# while attempts< max_attempts:
#     password = input("Enter password: ")
#     if password == correct_passord:
#         print("Login Successful")
#         break
#     else:
#         attempts = attempts + 1
#         print(" Incorrct Password")
# print(" Progarm ended")

# numbers = [ 10,20,30,40,50]
# for number in numbers :
#     if number == 40:
#         break
# print(number)

# correct_passord = "python123"


# for i in range(1,4):
#     password = input("Enter password: ")
#     if password == correct_passord:
#         print(" Login Successful")
#         break
#     else:
#         print(" Incorrect Password")
# print(" Program Terminated")

# continue
# numbers = [ 1,2,3,4,5]

# for number in numbers:
#     if number == 3:
#         continue

#     print(number)


# students = {"Ram": "Present", "Sita":"Absent", "Hari": "Present"}
# for student, status in students.items():
#     if status == "Absent":
#         continue
#     print(student, status) 


# counter

# marks = [80,40,30,70]
# passed = 0
# for mark in marks:
#     if mark>=50:
#         passed += 1
# print("Passed Students:", passed) 
# 
# accumulators

# expenses =  [1000, 3000, 4000]
# total = 0 
# for expense in expenses:
#     total = total + expense
# print(" Total expenses: ", total)


# search using loops 

# students = ["ram", "sita", "gita"]
# a = "ram" in students
# print(a)

# filtering using loop


# marks = [80, 35 , 90, 45]

# passed_marks = []

# for mark in marks:
#     if mark >= 50:
#         passed_marks.append(mark)
# print( "passed marks: ", passed_marks)        
# marks = [80, 35 , 90, 45]
# highest = marks[0]
# lowest = marks[0]
# for mark in marks:
#     if mark > highest:
#         highest = mark
#     if mark < lowest:
#         lowest = mark

# print( " Highest: ", highest)
# print( " Lowest :",  lowest)

# nested loop

# for i in range(1,4):
#     for j in range(1,3):
#         print(i,j)
