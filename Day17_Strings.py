# What is a String?
# A string is simply text.
# name = "Rajesh"

#example 1

name = "Rajesh"
print(name)
print(name[0])
print(len(name))
print(name.upper())
print(name.lower())

# access characters

name = "Mahesh"
print(name[2])

#length of string

name = "Mahesh"
print(len(name))

# convert to uppercase

name = "Mahesh"
print(name.upper())

# conver to lowercase

name = "Mahesh"
print(name.lower())

# replace text

company = "Google"
print(company.replace("Google", "Microsoft"))

name = "Rajesh"
print(name.replace("Rajesh", "Mahesh"))

# Check text exists

name = "Rajesh"
print("Raj" in name)

name = "Mahesh Babu"
print("Babu" in name)

# Split string

data = "python, Selenium, Java"
print(data.split(","))

names = "Rajesh,Suresh,Mahesh"
print(names.split(","))

numbers = "23,34,66"
print(numbers.split(","))

# Loop through string

name = "Rajesh"
for i in name:
    print(i)

# Example

title = "Dashboard"
if title == "Dashboard":
    print("Test passed")
