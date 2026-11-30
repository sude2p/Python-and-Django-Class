# Assignment: Student Information Management System
# Objective: Build a small Python program that manages student names and student information using lists, tuples, unpacking, memory references, and logical operators.
# Requirements
# Part A – Lists
# Create a list containing five student names.
<<<<<<< HEAD
students = ["ram", "shyam", "hari", "laxman", "sita"]

# Display the complete list.
print(students)

# Display the first and last student.
print(students[0],students[-1])

# Display the second and third students using slicing.
print(students[1],students[2])

# Add two new students using append().
students.append("arjun")
students.append("gita")
print(students)

# Insert one student at index 1 using insert().
students.insert(1,"vim")
print(students)

# Update one student's name using indexing.
students.insert(-1,"sahadev")
print(students)

# Remove one student using remove().
students.remove("shyam")
print(students)

# Display the total number of students using len().
print(len(students))

# Part B – Tuples
# Create a tuple containing a student's name, age, and city.
student = ("ram", 22, "dasrath")
=======
student_names = ["ram", "shyam", "laxman", "sita", "gita"]

# Display the complete list.
print(student_names)

# Display the first and last student.
print(student_names[0])
print(student_names[-1])

# Display the second and third students using slicing.
print(student_names[1])
print(student_names[2])

# Add two new students using append().
student_names.append("karna")
student_names.append("vhim")
print(student_names)

# Insert one student at index 1 using insert().
student_names.insert(1,"arjun")
print(student_names)

# Update one student's name using indexing.
student_names[0] = "ankit"
print(student_names)

# Remove one student using remove().
student_names.remove("vhim")
print(student_names)

# Display the total number of students using len().
print(len(student_names))

# Part B – Tuples
# Create a tuple containing a student's name, age, and city.
student = ("ram", 22, "ekantakuna")

>>>>>>> f95268eb35c069a63279af27bfab4d0ef5b5145a

# Display the tuple.
print(student)

# Access each element using indexing.
<<<<<<< HEAD
student = ("ram", 22, "dasrath")
print(student[0],student[1],student[2])
=======
print(student[0])
print(student[1])
print(student[2])
>>>>>>> f95268eb35c069a63279af27bfab4d0ef5b5145a

# Unpack the tuple into three separate variables.
name, age, location = student

# Display each variable.
print(name)
print(age)
print(location)

# Part C – Memory References
# Assign the student list to another variable using =.
<<<<<<< HEAD
student = ["ram", "shyam", "hari", "laxman", "sita"]
new_student = student

# Add a new student through the second variable.
new_student.append("karna")

# Display both variables and observe the result.
print(student)
print(new_student)

# Create a separate list using .copy().
new_student_copy = student.copy()

# Add another student to the copied list.
new_student_copy.append('bharat')

# Display the original and copied lists.
print(student)
print(new_student_copy)

# Part D – Logical Operators
# Create an age variable and a Boolean variable indicating whether the student has an identity card.
age = 23
=======
student_list = ["ram", "shyam", "laxman", "sita", "gita"]
new_student_list = student_list

# Add a new student through the second variable.
new_student_list.append("sudeep")

# Display both variables and observe the result.
print(student_list, id(student_list))
print(new_student_list, id(new_student_list))

# Create a separate list using .copy().
student_list_copy = student_list.copy() 

# Add another student to the copied list.
student_list_copy.append("hari")

# Display the original and copied lists.
print(student_list, id(student_list))
print(student_list_copy, id(student_list_copy))

# Part D – Logical Operators
# Create an age variable and a Boolean variable indicating whether the student has an identity card.
age = 22
>>>>>>> f95268eb35c069a63279af27bfab4d0ef5b5145a
has_identity_card = True

# Use and to check whether the student is at least 18 and has an identity card.
check = age >= 18 and has_identity_card
print(check)

# Use or to check whether the student has either a student card or a membership card.
<<<<<<< HEAD
has_student_card = True
has_membership_card = False

check_student = has_student_card or has_membership_card
print(check_student)

# Use not to reverse a Boolean value.
has_student_card = True
=======
has_student_card = False
has_membership_card = True
check_card = has_student_card or has_membership_card
print(check_card)

# Use not to reverse a Boolean value.
>>>>>>> f95268eb35c069a63279af27bfab4d0ef5b5145a
print(not has_student_card)