# Example 1: Convert all names to uppercase (using map)
names = ["harish", "gauri", "sakshi", "supriya"]
lower_names=list(map(lambda name:name.upper(), names))
print(lower_names)

# Example 2: Filter numbers greater than 50 (using filter)
numbers = [10, 55, 67, 32, 90, 45]
greater_than_50=list(filter(lambda num:num>50,numbers))
print(greater_than_50)

# 3. Return length of each word
words = ["apple", "banana", "kiwi", "grapes"]
length_word=list(map(lambda word :len(word),words))
print(length_word)

# 🔹 filter Problems

# 5. Filter odd numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
odd_numbers=list(filter(lambda x:x%2!=0,numbers))
print(odd_numbers)

# 6. Keep words with length > 5
name=["amol","omkar","chaityana","gajana","annabagal","akash","ashutosh"]
length_num=list(filter(lambda nam: len(nam)>5 ,name))
print(length_num)

# Filter ages eligible to vote (>= 18)
ages = [10, 15, 18, 20, 25, 12, 30]
votaing=list(filter(lambda x: x>18 ,ages))
print(votaing)

# combo problems using filter and map 
# Salaries between 40k–80k → increase by 10%
salaries = [25000, 45000, 60000, 80000, 95000]
in_betewwn_salary=list(map(lambda x: x*1.1 ,filter(lambda x: 40000 <=x  <=600000 , salaries)))

print(in_betewwn_salary)


salaries = [25000, 45000, 60000, 80000, 95000]

in_between_salary = list(
    map(lambda x: x*1.1, filter(lambda x: 40000 <= x <= 80000, salaries)))
print(in_between_salary)


# 10. Names starting with 's' → uppercase
names = ["harish", "sanjana", "sakshi", "gauri", "supriya"]
s_names=list(filter(lambda name:name[0]=="S",map(lambda name:name.upper(),names)))
print(s_names)

# Square only even numbers in a list
numbers = [1, 2, 3, 4, 5, 6]
result=list(filter(lambda x: x%2==0,map(lambda x:x*x,numbers)))
print(result)

# Convert words longer than 4 characters into uppercase
words = ["hi", "hello", "python", "java", "ai"] 