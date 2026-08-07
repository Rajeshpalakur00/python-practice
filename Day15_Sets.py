# In sets duplicates automatically removes it will not allow duplicates

# Example 1 - Create set

numbers = { 10, 20, 10, 20, 30}
print(numbers)

# Example 2 - Add value

numbers = {1, 20, 30, 3}
numbers.add(23)
print (numbers)

# Example 3 - Remove value

numbers = { 30, 40, 60, 90}
numbers.remove(40)
print(numbers)

# Example 4 - Count value

numbers = { 10, 20, 30}
print(len(numbers))

# Example 5 - Loop

fruits = { " Apple", "Mango", "Banana"}
for fruit in fruits:
    print(fruit)

# Example 6 - 
employe_ids = {100,101,102,101,100}
print(employe_ids)

# Example 7 - Check value exixts

fruits = {"Apple", "Mango", "Banana"}
print("Mango" in fruits)

# Example 8

skills = {"python", "SQL"}
skills.add("Selenium")
print(skills)