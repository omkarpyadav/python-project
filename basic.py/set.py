'''
it is comma sep values/elements within culy braces{}
synatx:
var={v1,v2,v3}

it is unorder, heterogeneous collection of IMMUTABLE elements only where duplicates
are not allowed

'''
# student={'omkar','varun','arun'}
# print(student)
# print(f'id of student befor change{id(student)}')

# student.add('kunal')
# print(f'id of student after change{id(student)}')
# print(student)


# methods

# add=> used to add element 
# s={10,20,30}
# s.add(46)
# s.remove(20)   
# s.discard(20000)
# s.pop()

# print(s)
# s={10,20,30}
# print(s.pop())
# print(s)
# s={}
# print(type(s))

# s=set()
# print(type(s)) 

# t={1:1,2:4}
# print(type(t))

# s1={11,22,33,44,55,66,77}
# s2={55,66,77,88,99,100}
# s3={55,66,101,102,103}
# l={55,66,12,13,14}
# s=s1.intersection(s2)
# print(s)
# print(s1.intersection(s2,s3,l))

# s1={11,22,33,44,55,66,77}
# s2={55,66,77,88,99,100}
# s3={55,66,101,102,103}
# print(s1.intersection_update(s2))
# print(s1.difference(s2))
# print(s2.difference(s1))
# print(s1.symmetric_difference(s2))


# num=int(input("enter a number: "))
# for i in range (2,num):
#     if num%1==0:
#         print(num,"this no is not prinme no")
#         break
#     else:
#         print(num,"number is not prime")

num=int(input('enter a no: '))
if (num%3==0 and num%5==0): 
    print("clnguage")
elif num%5==0:
    print("language")
elif num%3==0 : 
    print("c")