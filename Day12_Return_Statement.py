#Because the function only printed the answer.
#It never gave the answer back.

#return - Function sends answer back

#Difference Between print and return 
#print = Show answer on screen
#return = Give answer back

#print() → Display value
#return → Send value back
# or 
#Function = Sender
#return = Package
#Variable = Receiver

#example 1

def add(a,b):
    return a+b
result = add(10,20)
print(result)

#example 2

def square(number):
    return number * number
result = square(5)

print(result)

#example 3

def get_company():
    return "Google"
result = get_company()
print(result)

#example 4

def multiply(a,b):
    return a * b
result = multiply(2,5)
print(result)

#example 5

def get_name():
    return "Rajesh"
name = get_name()

print (name)

#example 6

def check_age(age):
    if age >= 18:
        return "Eligible"
    else:
        return "Not eligible"
result = check_age(20)
print(result)

# example 7

def check_vote(Eligible):
    if Eligible >= 18:
        return "Yes"
    else:
        return "No"
age_input = int(input("Enter your age"))
result = check_vote(age_input)
print(result)

# Example 8 - login password

def login(password):
    if password == "admin":
        return " Login Succesful"
    else:
        return " Login Failed"
user_password = input("ENter your password")
result = login(user_password)
print(result)

# Example 9 - ATM Balance check

def get_balance():
    return 5000
balance = get_balance()
print ("Available balance: ", balance)

# Example 9 

def login(password):
    if password == "ADMIN":
        return "Login Success"
    else:
        return "Login failed"
user_input = ""

while user_input != "ADMIN":
    user_input = input("Enter your password")
    result = login(user_input)
    print(result)
print("Welcome")

# Example 10 -
def login_1(password_1):
    return password_1 == "admin1"
user_password1 = ""
while not login_1(user_password1):
    user_password1 = input("Enter your correct password")
print("login SUCCESS")


