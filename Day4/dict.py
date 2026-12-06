# "key", "Value" pair

# #Example
# student = { 
#         "name": "Ram",
#         "age": 22,
#         "city" : "Kathmandu"
           
#            }

# print(student)

# student = {}
# print(student)

# student = dict()
# print(student)

# # accessing values

# student = { 
#         "name": "Ram",
#         "age": 22,
#         "city" : "Kathmandu"
           
#            }
# print(student["name"])
# print(student["age"])
# print(student["city"])

# print(student["marks"])

# get()

# student = { 
#         "name": "Ram",
#         "age": 22,
#         "city" : "Kathmandu"
           
#            }

# print(student.get("name"))
# print(student.get("email"))

# print(student.get("email", 2))

# add new item
# student = { 
#         "name": "Ram",
#         "age": 22,
#         "city" : "Kathmandu"

        
#            }

# student["is_active"] = True
# print(student)
# update 

# student = { 
#         "name": "Ram",
#         "age": 22,
#         "city" : "Kathmandu"

        
#            }

# student["name"] = "Hari"
# print(student)



# student = { 
#         "name": "Ram",
#         "age": 22,
#         "city" : "Kathmandu"

        
#            }

# removed_value = student.pop("city")
# print(removed_value)
# print(student)



# student = { 
#         "name": "Ram",
#         "age": 22,
#         "city" : "Kathmandu"

        
#            }
# print(student.popitem())
# print(student)

#clear()

# student = { 
#         "name": "Ram",
#         "age": 22,
#         "city" : "Kathmandu"}

# student.clear()
# print(student)

# student = { "name": "Ram", "age": 22, "city": "Kathmandu"}
# print(student.keys())
# print(student.values())
# print(student.items())

# student = { "name": "Ram", "age": 22, "city": "Kathmandu"}
# print( " Student Details")
# for key, value in student.items():
#     print(key, ":", value)

# Nested Dictionary:
# 
# students = {
#     "student1":{
#         "name": "Ram",
#         "age": 22,
#         "city": "kathmandu"
#     },
#     "student2":{
#         "name": "Shyam",
#         "age": 23,
#         "city": "Lalitpur"
#     }
# } 

# print(students)

# print(students["student1"]["name"])
# print(students["student2"]["age"])
# students["student1"]["age"] = 30
# print(students)

# students["student3"] = {"name": "Sita", "age": 20, "city": "Bhaktapur"}
# print(students)


# # set
# numbers = {10, 20,20,30,30,40}
# print(numbers)
# numbers = [10,30,40,40,50]
# numbeers = set(numbers)
# print(numbeers)

# #crud for set
# # add()
# fruits = {"apple", "banana"}
# fruits.add("mango")
# print(fruits)

# update
# fruits = {"apple", "banana"}
# fruits.update(["mango","orange","grapes"])
# # fruits.update("mango")
# print(fruits)

# remove()
# fruits = {"apple", "banana"}
# fruits.remove("pearl")
# print(fruits)

#discard()
# fruits = {"apple", "banana"}
# fruits.discard("peral")
# print(fruits)

# pop
fruits = {"apple", "banana"}
fruits.clear()
print(fruits)


registered_emails = {"ram@gmail.com", "sita@gmail.com", "hari@gmail.com"}
new_email = "ram@gmail.com"
if new_email in registered_emails:
    print("Email already registered") 
else:
    print("Email is available")

# mathematical operation

# union
python_students = {"Ram", "Sita", "Hari", "Gita"}
django_students = {"Sita","Hari","Shyam", "Mina"}

# all_students = python_students | django_students
all_students = python_students.union(django_students)
print(all_students)

# intersection
common_students = python_students & django_students
common_students = python_students.intersection(django_students)
print(common_students)

# difference
only_python = python_students - django_students
django_students = django_students - python_students
print(only_python)
print(django_students)

