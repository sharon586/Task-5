# Task 1: User Info Manager (Functions + Dictionary)
# •	Create a function: 
# def create_user(name, age, role):
# •	Return user as a dictionary 
# •	Store multiple users in a list 
# •	Print all users 
# 👉 Add:
# •	Format names using .title() 

# # Function to create a user
def create_user(name, age, role):
    user = {
        "name": name.title(),   # Format name using .title()
        "age": age,
        "role": role
    }
    return user

users = []

# Adding users
users.append(create_user("sharon", 22, "developer"))
users.append(create_user("ravi kumar", 25, "analyst"))
users.append(create_user("anushka", 28, "manager"))

print("User Details:\n")

for user in users:
    print(f"Name: {user['name']}")
    print(f"Age: {user['age']}")
    print(f"Role: {user['role']}")
    print("-" * 20)

# Task 2: Dynamic Calculator (*args)
# •	Create: 
# def calculate_total(*numbers):
# •	Return sum of all numbers 
# •	Accept unlimited inputs 
# 👉 Bonus:
# •	Also return average 
# ________________________________________

def calculate_total(*numbers):
    total = sum(numbers)
    
    if len(numbers) == 0:
        return 0, 0
    
    average = total / len(numbers)
    return total, average

total, avg = calculate_total(10, 20, 30, 40)

print("Total:", total)
print("Average:", avg)

# 🔹 Task 3: Keyword Config System (**kwargs)
# •	Create: 
# def system_config(**settings):
# •	Print all key-value pairs 
# 👉 Example:
# mode: debug
# version: 1.0
# ________________________________________

def system_config(**settings):
    for key, value in settings.items():
        print(f"{key}: {value}")

system_config(mode="debug", version="1.0", theme="dark")

# Task 4: Factorial Service (Recursion)
# •	Create: 
# def factorial(n):
# •	Handle: 
# o	n = 0 
# o	negative numbers (show error) 

def factorial(n) :
    if n < 0:
        return "Error: Factorial not defined for negative numbers"
    
    if n == 0:
        return 1
    
    return n * factorial(n - 1)


print(factorial(5))   # 120
print(factorial(0))   # 1
print(factorial(-3))  # Error

# Task 5: Memory Optimization (Generator)
# •	Create: 
# def square_generator(n):
# •	Yield squares instead of storing in list 
# 👉 Compare:
# •	Normal list vs generator (print type) 

def square_generator(n):
    for i in range(n):
        yield i * i

gen = square_generator(5)

for value in gen:
    print(value)
def square_list(n):
    return [i * i for i in range(n)]

lst = square_list(5)
print(lst)
gen = square_generator(5)
lst = square_list(5)

print("Generator type:", type(gen))
print("List type:", type(lst))

# Task 6: Exception Handling Module
# •	Take input: 
# o	numerator 
# o	denominator 
# •	Handle: 
# o	divide by zero 
# o	invalid input 
# 👉 Always print:
# Program Completed


def divide_numbers():
    try:
        numerator = float(input("Enter numerator: "))
        denominator = float(input("Enter denominator: "))
        
        result = numerator / denominator
        print("Result:", result)
    
    except ZeroDivisionError:
        print("Error: Cannot divide by zero")
    
    except ValueError:
        print("Error: Invalid input (enter numbers only)")
    
    finally:
        print("Program Completed")


divide_numbers()

# Task 7: File Handling
# •	Create file: team_data.txt 
# •	Write user details into file 
# •	Read and display content 
# 👉 Bonus:
# •	Check if file is closed 


users = [
    {"name": "Shiny", "age": 30, "role": "Developer"},
    {"name": "Ravi", "age": 25, "role": "Analyst"},
    {"name": "Anushka", "age": 28, "role": "Manager"}
]

file = open("team_data.txt", "w")

for user in users:
    file.write(f"Name: {user['name']}, Age: {user['age']}, Role: {user['role']}\n")

print("Is file closed after writing?", file.closed)

file.close()

print("Is file closed now?", file.closed)


file = open("team_data.txt", "r")

print("\nFile Content:\n")
print(file.read())

file.close()
