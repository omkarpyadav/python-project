'''
list,dict,set

new list=[exp for var in iterable]
new list=[exp for var in iterable if condition]
new_list=[exp1 if condition else exp2 for var in iterable]
'''
numbers=[1,2,3,4,5,6,7]
square=[num**2 for num in numbers]
print(square)

name=["kunal","ram","amol"]
std=[names.upper() for names in name]
print(std)

numbers=[1,2,3,4,5,6,7,8,9,10]
square_odd=[num**2 for num in numbers if num%2!=0]
print(square_odd)

students={"kunal":70,"ram":68,"sham":89,"omkar":100}
passed_student=[name for name in students if students[name]>70]
print(passed_student)

numbers=[1,2,3,4,5,6,7,8,9,10]
l=[num**2 if num%2==0 else num**3 for num in numbers]
print(l)

students={"kunal":70,"ram":34,"sham":20,"omkar":100}
l=[name.upper() if students[name]>40 else name.lower() for name in students]
print(l)