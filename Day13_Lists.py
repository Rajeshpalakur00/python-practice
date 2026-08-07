# A List is a collection of values.
# syntax
# variable_name = [value1, value2, value3]

#example1

names = ["Rajesh", "Suresh", "Ramesh"]
print(names)

# access individual values - access first value

print(names[0])
print(names[1])
print(names[2])

#example2 - Store numbers in list

marks = [90, 60, 30]
print(marks)
print(marks[1])
print(marks[0])
print(marks[2])

# Mixed data types

data = ["Rajesh", 26 , True]
print(data)

# Change Value

names = ["Rajesh", "Suresh", "Ramesh"]
names[1] = "Mahesh"
print(names)

# Add value

names = ["Rajesh", "Mahesh"]
names.append("suresh Kumar")
print(names)

# Remove value

names = ["Rajesh","Mahesh", "Suresh Kumar"]
names.remove("Mahesh")
print(names)

# Length of lists
names = ["Rajesh","Mahesh", "Suresh Kumar", 10 , True]
print(len(names))

# automation example

users = ["User1", "User2", "User3"]
for user in users:
    print("login with ", user)

# automation example

users = ["User1", "User2", "User3"]
for x in users:
    print(users)

# Print individual values

names = ["Rajesh","Kiran","suresh"]
print(names[0])
print(names[1])
print(names[2])

# store marks

marks = ["90","60","30"]
print(marks[0])
print(marks[1])
print(marks[1])

# modify value

names = ["Rajesh","Kiran","suresh"]
names[1]= "mahesh"
print(names)

# add value

marks= [90,60,30]
marks.append(25)
print(marks)

names=["Rajesh","Suresh","Mahesh"]
names.append("mahesh")
print(names)

# remove value

names = ["Rajesh","suresh","mahesh","satish"]
names.remove("Rajesh")
print(names)

# count items

users= ["user1","user2","user2","user3"]
print(len(users))

# loops

names = ["rajesh","suresh","satish"]
for X in names:
    print(X)


marks =[90,60,30]
for score in marks:
    print(score)

#Mini Project - Student names

Students = [" Rajesh","suresh","satish"]
for student in Students:
    print("Student:", student)

#Mini Project - Marks calculator

Marks = [90,60, 30]
for mark in marks:
    print("Stu:", mark)

# project 3 - Total marks

Marks = [90,60,30]
total = 0
for mark in Marks:
    total = total + mark
print(total)

# project 4 Highest number:

numbers = [25, 30, 50, 1, 260]

Highest = numbers[0]
for x in numbers:
    if x > Highest:
        Highest = x
print(Highest)

# project 5 Login user:

users = ["user1", "user2","user3"]
for i in users:
    print("Login with:", i)