'''
reduce()

=>reduce() is an inbuilt higher order function which reduces a
sequances into a single value
=> by processing the sequance
=>first we have to import "funtools" module.

syntax-----
var_name=reduce(funcction,sequance)



🔹 What is reduce?

reduce comes from the functools module.
It takes:

A function (with two arguments)

An iterable (like a list, tuple)

Optionally, an initial value

Then it reduces the iterable into a single result
'''
# problems on reduce function
# Sum of numbers
from functools import reduce 
nums = [1, 2, 3, 4, 5]
sum=reduce(lambda a,b:a+b,nums)
print(sum)


# 2. Product of a list
from functools import reduce
nums = [2, 3, 4, 5]
mul=reduce(lambda a,b:a*b,nums)
print(mul)

# Maximum element

nums = [12, 45, 7, 23, 89, 34]
from functools import reduce
max=reduce(lambda a,b:a*b,nums)
print(max)

# 4. Concatenate strings
words = ["I", "love", "Python"]
con_string=reduce(lambda a,b: a +"         "+ b ,words)
print("concatenated",con_string)

# 5. Flatten a list of lists
lists = [[1, 2], [3, 4], [5, 6]]
flatten_result = reduce(lambda a, b: a + b, lists)
print("Flattened:", flatten_result) 