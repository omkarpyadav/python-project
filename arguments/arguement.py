print("hello word")
# Write a function multiply(a, b=2) that
# multiplies two numbers. Call it with:
def mul(a,b=2):
    multication=a*b
    return multication
print(mul(4))

# Define a function introduce(name, age) that prints:
"My name is <name> and I am <age> years old."
def information(name,age):
    print(f' My name is {name} and i am {age} years old')
    
information("omkar",21)
information(name="omkar", age=21)

# Create a function power(base, exponent=2) that returns base raised to the exponent.
# Test it with power(5), power(2,3).
def power(base,exponent):
    po=base**exponent
    return po

print(power(2,3))

# Write a function average(*numbers) that calculates the average
# of any number of values.
# Example: average(2,4,6,8) → 5.0

def sum(*x):
    sum=0
    for i in x:
        sum=sum+i
    print(sum)
sum(10,30,30,490,49849)


def mul(*x):
    multi=1
    for i in x:
        multi=multi*i 
    print(multi)
mul(3,4,5,6)

# Write a function student_info(**kwargs) that accepts any student details 
# (name, age, grade, city, etc.) and prints them in key-value form

def students(**x):
    for a,b in x.items():
       print(f'{a}:{b}')
       
students(name="omkar",age=22,grade="a",city="parabhani",)


# Define a function greet(name, /, message="Hello") that forces name to be positional-only.
def greet(name,message="hello"):
    print(f'{message}{name}')
    

greet("omkar")
greet("omkar","good morning")

# Calculate function with mixed arguments

def calculate(a, b, /, *,operation="add"):
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        return a / b if b != 0 else "Division by zero error"
    else:
        return "Invalid operation"

print(calculate(10, 5, operation="subtract"))  # 5
print(calculate(6, 2, operation="multiply"))   # 12