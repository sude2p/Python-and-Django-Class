age =25

# float
price =  250.59
# string
name = "ram"

# bool
# is_active  = True
# is_admin =  False
# print(type(is_active))

# # None
# middle_name = None
# print(type(middle_name))

# value  = None
# if value is None:
#     print( "No value")

# name = "python"
# name  = "java"
# print(name)


#  .strip()

name =  "   Ram Sharma    "
clean_name  = name.strip()
print(clean_name)
text = "python"
print(text.upper())
print(text.lower())
print(text.capitalize())
print(text.count("p"))

#.split()
skills = "python django node"
result = skills.split()
print(result)

email = "ram@gmail.com"
result = email.split("@")
print(result)

data  = "Ram,20, Kathmandu"
result  = data.split(",")
print(result)

# .join()

skills = ["python", "Django",  "Sql"]
result = ",".join(skills)
print(result)

words = ["learn", "python", "backend"]

sentence = str(words)

print(sentence)
print(type(sentence))

user_input = " Python, Django, SQL  "
# clean_data = user_input.strip()
# print(clean_data)
# skills= clean_data.split(",")
# print(skills)

skills =   [ skill.strip() for skill in user_input.strip().split(",")]
print(skills)

skills= []
for skill in user_input.strip().split(","):
    skills.append(skill.strip())
print(skills)    

   

    

# fstring
name = "Hari"
age = 34
print(f"My name {name} I am {age} years old")

price = 400
quantity =3

print(f"total price= {price*quantity}")

price  = 134.12234
price1 = 1224.56
print(f"Price :{price:.2f}")





#  My name is Hari  I  am 34 years  old



# students = ["ram", "sita", "gita"]
# choice =  "ram" in students
# print(choice)

location = (27.7172, 85.3240)
print(f"Latitude: {location[0]}")





