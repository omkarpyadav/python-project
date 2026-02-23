students=('jay','ajay','vijay',['om','sham','ram','varun'],'sujay')
# print(students[1])
# print(students[3][1])
# print(students[3][1][1])
# print(students[-1:-5:-3])
print(students[-2][-1:-3:-1])
# print(students[3][2][::-1])

t=1,2,3
print(type(t))

t=[1,2,3,4,5]
print(type(t))

student1=['jajay','arjun','kana']
student2=('jajay','arjihuihiuhun','kana')
from sys import getsizeof
print(getsizeof(student1))
print(getsizeof(student2))

'''
difference between list and tuples
tuples fast execute        list slow execute
tuples memory efficient 

'''
# packing and unpaking
t=(11,22,333,444)
x,y,z,a=t
print(x)
print(y)
print(z)
print(a)


a=22
b=333
c=444
t=a,b,c
print(t)


l=[10,20]
a,b=l
print(a)
print(b)