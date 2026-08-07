# What is a Tuple?

# A Tuple is a collection of values, just like a List.

#Why Do We Need Tuples?
# Tuple values cannot be changed.
#List = Editable
#Tuple = Read Only

# Example 1

days = ("Mon", "Tue", "Wed")
print(days)
print(days[0])
print(days[1])
print(days[2])

# Example 2

Months = ("Jan", "Feb", "March")
print(Months)
print(Months[1])
print(Months[0])
print(Months[2])

# Example 3

numbers = ( 30, 60, 90)
for number in numbers:
    print(number)

# Example 4 - Print the Highest number

Numbers = ( 10, 25, 60, 3, 70)
Highest = Numbers[0]
for x in Numbers:
    if x > Highest:
        Highest = x
print(Highest)

# Example 5 - total of numbers

NUMBERS = (1, 30, 5, 90)
total = 0
for i in NUMBERS:
    total = total + i
print (total)




