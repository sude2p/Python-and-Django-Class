# list
<<<<<<< HEAD
# askdjasdjkasdjkasjkdasjkdjka
#list121212
=======

student1 = "ram"
student2 = "shyam"
student3 = "gita"

student = ["ram", "shyam", "gita"]
print(student)

# features
# ordered 
# mutable

student = [ "Ram", 35, 34.4, True]
print(student)

# list indexing

student = ["ram", "shyam", "gita"]
print(student[0])
print(student[2])

#negative indexing

print(student[-1])
print(student[-2])

#list slicing
# sytax
# list[start:end]

student = ["ram", "shyam", "gita"]
print(student[0:2])

numbers = [ 10,20,30,40,50]
print(numbers[:3])
print(numbers[2:])
print(numbers[:])

# modify lists( mutable)
# update
students = [ "Ram", "Shyam", "Hari"]
students[1] = "Gita"
print(students)

# append
# list_name.append(value)

students = [ "Ram", "Shyam", "Hari"]
students.append("Laxman")
students.append(["Rita", "Gita"])
print(students[4])
print(students)

# insert

students = [ "Ram", "Shyam", "Hari"]
students.insert(1, "Gita")
print(students)

# remove
students = [ "Ram", "Shyam", "Hari"]
students.remove("Ram")
print(students)

#pop
students = [ "Ram", "Shyam", "Hari"]
removed_student = students.pop()
print(removed_student)
print(students)


students = [ "Ram", "Shyam", "Hari"]
removed_student = students.pop(1)
print(removed_student)
print(students)

# length
students = [ "Ram", "Shyam", "Hari"]
print(len(students))


students = [ "Ram", "Shyam", "Hari"]
print("R" in students)

# example

cart = ["Laptop", "Mouse", "Keyboard"]
print("Original Cart :", cart)

cart.append("Headphone")
print( "After adding: ", cart)

cart.remove("Mouse")
print("Afer removing: ", cart)

print( "Total Products: ", len(cart))


## Tuple

# variable = (item1, item2)

student = ("Ram", 22, "Kathmandu")
print(student[0])
print(student[1])

# slicing
numbers = (1,2,3,4)
print(numbers[1:3])

a = (10,)
b = (10)

print(type(a))
print(type(b))

# list and tupe unpacking

student = ("Ram", 22, "Sanepa")
name, age, location = student
print(name)
print(age)
print(location)

# Memory reference 
a = [10,20,30]
b = a.copy()
print(id(a))
print(id(b))
b.append(40)
print(a)
print(b)

# logical opeator

# and
# or 
# not

# True
#False

#Example

is_student = True
is_logged_in = False
print(is_student)
print(is_logged_in)

# and operator 

age = 22
has_id = True

result = age <=18 and has_id

print(result)


# or opeator
has_student_card = False
has_membership_card = True
result = has_student_card or has_membership_card
print(result)

# not operator

# not True = False
# not False = True

#example

is_absent = True
result = not is_absent
print(result)


>>>>>>> 8418de7138a3f547158e4736343a05b98e03a65f

