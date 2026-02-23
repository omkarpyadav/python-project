'''
map function .
map function is a higher order function which takes a function and sequance 
as an argument 
map function execute a specified function to each element of sequance and can change 
the element.
synatx
mapper =map(function, sequance) 
'''
l=[11,22,33,44,55,66,77]
new_list=list(map(lambda x: x+2,l))
print(new_list)

# Convert a list of integers into their squares using map().
nums = [1, 2, 3, 4, 5]
result=list(map(lambda x:x**2,nums))
print(result)

# Use map() to convert a list of strings into uppercase.
words = ["hello", "world", "python"]
result=list(map(lambda x:x.upper(),words))
print(result)

# Add two lists element-wise using map().

a = [1, 2, 3]
b = [4, 5, 6]
result=list(map(lambda x,y:x+y,a,b))
print(result)

# Use map() to check if numbers in a list are even or odd.

nums = [10, 15, 20, 25]
result=list(map( lambda x:"even" if  x%2==0 else "odd" ,nums))
print(result)

# Apply a function to a dictionary’s keys using map().

data = {"a": 1, "b": 2, "c": 3}
result=dict(map(lambda x:(x[0].upper(),x[1]),data.items()))
print(result)

# combine problem of both using map and filter function
# Square only the even numbers
nums = [1, 2, 3, 4, 5, 6]
result=list(map(lambda x:x**2,filter (lambda x:x%2==0,nums)))
print(result)

# Add 10 to numbers greater than 50
nums = [20, 55, 80, 35, 100]
result = list(map(lambda x:x+10,filter (lambda x:x>50,nums)))
print(result)

#Extract lengths of words starting with "p"
words = ["python", "java", "perl", "ruby", "php"]
result =list(map(lambda x:len(x),filter (lambda x:x[0].lower()=="p",words)))
print(result)  

#  list(map(len, filter(lambda w: w.startswith("p"), words)))
#Extract lengths of words starting with "p"
words = ["python", "java", "perl", "ruby", "php"]
result =list(map(len,filter (lambda x:x[0].lower()=="p",words)))
print(result)  

# Clean up strings (strip) but only keep those containing “a”
words = ["  apple ", " banana", " kiwi ", "pear "]
result = list(map(str.strip, filter(lambda w: "a" in w, words)))
print(result)  
# Output: ['apple

# et lengths of names that start with vowel
names = ["Eve", "Oscar", "Uma", "Bob", "Ian"]
result = list(map(len, filter(lambda n: n[0].lower() in "aeiou", names)))
print(result)  