# Why Dictionary?
# Without dictionary: All related information is stored separately.
# With dictionary: Everything is stored together.

# Dictionary Structure
# dictionary_name = { "key": value }

employee = {
    "name" : "Rajesh",
    "age" : 26,
    "role" : "Associate Consultant"
}

print(employee)

print(employee["name"])
print(employee["age"])
print(employee["role"])

# Loop Through Dictionary

student = {
    "name" : "Rajesh",
    "age" : 26
}

for key in student:
    print(key)

# Add New Value

student = {
    "name" : "Rajesh",
    "age" : 26
}

student["city"] = "chennai"

print(student)

# Modify Value

student = {
    "name" : "Rajesh",
    "age" : 26
}

student["name"] = "Mahesh"
print(student)
