'''
1. What is a higher-order function?

A function that either takes another function as input
or returns a function as output. Examples: map, filter, reduce.
there is higher order function in python
map()
filter()
reduce()

filter()
what is a filter function in python

In Python, the filter() function is a built-in function that is used to filter elements
of an iterable (like a list, tuple, or string) based on a condition.

It takes two arguments:

A function – that returns True or False (used as the filter condition).

An iterable – like a list, tuple, or string.

It returns an iterator containing only the elements for which the function returned True.

Syntax:
filter(function, iterable)


function: A function that tests each element of the iterable.

iterable: The sequence to filter.

If function is None, it simply removes items that are False (like 0, '', [], None, etc.)
'''
# Problem: Use filter() to return only even numbers from a list.

nums = [1, 2, 3, 4, 5, 6]
li=list(filter(lambda x :x%2==0,nums))
print(li)

# Problem: From a list of words, keep only those longer than 3 characters.
words = ["hi", "sun", "apple", "dog", "banana"]
word=list(filter(lambda x: len(x)>=3,words))
print(word)

# Problem: Use filter() to find palindromes from a list of strings.

words = ["madam", "apple", "racecar", "hello", "level"]
word=list(filter(lambda x: x==x[::-1],words))
print(word)

text="python is a programming language"
vowels=filter(lambda x:x.lower() in'aeiou',text)
print(list(vowels))

# higher oreder function
# filter function
# filter(fun,iterable)
numbers=[1,2,3,4,5,6,7,8,9,10]
def iseven(num):
    if num>4:
        return True
print(list(filter(iseven,numbers)))

numbers=[1,2,3,4,5,6,7,8,9,10]
print(list(filter(lambda num: num>4 ,numbers)))

numbers=[1,2,3,4,5,6,7,8,9,10]
print(list(filter(lambda num : num%2==0 ,numbers)))
# wap to filter a number of iterable which is
# divisable by 5
numbers=[4,5,9,10,7,15,8,15,25,89,75]
print(list(filter(lambda num: num%5==0,numbers)))

students=['kunal','vijay','arun','vishwanath','manoj',
          'ram','pravin','ajay','sujay','vaibhav']
print(list(filter(lambda char: len(char)==5  ,students)))

students=['kunal','vijay','arun','vishwanath','manoj',
          'ram','pravin','ajay','sujay','vaibhav']
print(list(filter(lambda name: name[0]=="v",students)))

students=['kunal','vijay','arun','vishwanath','manoj',
          'ram','pravin','ajay','sujay','vaibhav']
print(list(filter(lambda name: name[-3:]=="jay",students)))

result={'harish':30,'kshiij':78,'gauri':90,'bhavana':21,
        'sanjana':94,'sakshi':34,'supriya':67}
# filer print list of name failed student
print(list(filter(lambda name: result[name]<40,result)))
# for name,result in result.items():
#     filter
#     print(name) no work like that

emp={'harish':30000,'kshiij':78000,'gauri':90000,'bhavana':21000,
        'sanjana':94000,'sakshi':34000,'supriya':67000}
print(list(filter(lambda name: emp[name]>50000 and emp[name]<80000,emp)))




data = {
    "apple": 3,
    "banana": 7,
    "cherry": 2,
    "date": 5
}
# keep only items whose key starts with 'b'
name=list(filter(lambda x: x[0]=="b",data))
print(name)
# # keep only items with value > 3
filtered = dict(filter(lambda item: item[1] > 3, data.items()))
print(filtered)  # {'banana': 7, 'date': 5}
# Filter even values
data = {"a": 5, "b": 2, "c": 8, "d": 11}
result=dict(filter(lambda x: x[1]%2==0 ,data.items()))
print(result)
# Filter by string length
words = {"x": "hi", "y": "hello", "z": "yes", "w": "python"}
result=dict(filter(lambda x:len(x[1])>=3,words.items()))
print(result)
# Filter students with passing marks
scores = {"Alice": 45, "Bob": 67, "Clara": 89, "David": 32}
result=dict(filter(lambda name:name[1]>50,scores.items()))
print(result)

# Filter employees by age > 25 and salary > 40000
employees = {
    "E1": {"age": 23, "salary": 45000},
    "E2": {"age": 30, "salary": 50000},
    "E3": {"age": 28, "salary": 38000},
    "E4": {"age": 40, "salary": 60000}
}

result=dict(filter(lambda x: x[1]["age"]>=25
                   and x[1]["salary"]>=40000,employees.items()))
print(result)



# Filter dictionary by value type (only lists)

data = {"a": [1,2], "b": "hello", "c": [3,4,5], "d": 100}
result = dict(filter(lambda item: isinstance(item[1], list), data.items()))
print(result)
