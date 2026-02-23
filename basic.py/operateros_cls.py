'''
operators 
...arithmetic operator

'''
# n1=78
# n2=89
# print(n1+n2)

# ns1="omkar"
# ns2="yadav"
# print(ns1+ns2)

# l1=[6,2,3,4,4]
# l2=[7,46,67,78]
# print(l1+l2)

# s1=89
# s2=67
# print(s1-s2)

# m1=98
# m2=2
# print(m1*m2)

# name="rahul"
# print(name*6)

# a=10
# b=2
# print(a/b)
# print(a//b)
# n1=-10
# n2=3
# print(n1//n2)

# num=5
# print(num**2)
# print(num**5)

# a=10
# b=3
# print(a%b)

# num=eval(input("enter a no: "))
# if num%2==0:
#     print(f"{num} is even numbers")
# print("coading...")

# num=eval(input("enter a no: "))
# for i in range(0,100,1):
#     if num
# numbers=[-11,22,33,-44,55,66,-77,88,-99]
# for num in numbers:
#     if(num>0):
#         print(num)
        
        
numbers=[11,22,33,44,55,66,77,88,99]
for num in numbers:
    if(num>50):
        print(num)
        
numbers=[11,22,33,44,55,66,77,88,99,15,50,665]
for num in numbers:
    if(num%5==0):
        print(num)
    
    
numbers=[11,22,33,44,55,66,77,88,99,15,50,665]
for num in numbers:
    if(num%2!=0):
        print(num)
        
# num=eval(input("enter a no: "))
# for i in range(1,21):
#     print(num,'*',i,'=',num*i)

students=["jay","pavan","vijaykumar","ram","lalit","om"]
# wap to iterate name=>no of character less than 4

for name in students:
    if len(name)<4:    
        print(name)
        
students=["Jay Pawar","Pavan kale","Vijaykumar Reddy","ram Yadav","Lalit Mukharaji","om bhagat"]
for i in students:
    if i.istitle():
        print(i)
        

students={"Jay Pawar":89,"Pavan kale":21,"Vijaykumar Reddy":90,"ram Yadav":31}
for name,marks in students.items():
    if marks>=40:
        print(name)
        
    
fail=[]
students={"Jay Pawar":89,"Pavan kale":21,"Vijaykumar Reddy":90,"ram Yadav":31}
for name,marks in students.items():
    if marks<40:
           print(name)
           fail.append(name)
print(fail)

emp_data={"Jay Pawar":89000,"Pavan kale":21000,"Vijaykumar Reddy":90000,"ram Yadav":31000}
# print set of employee<5000
sal=set()
for name,salary in emp_data.items():
    if salary<50000:
        print(name)
        sal.add(name)
print(sal)


# num=eval(input("enter a number:"))
# if num>0:
#     print("the no is positive")
# else:
#     print("the no is negative")
# print("the end")

# num=eval(input("enater a no :" ))
# if num%10==0:
#     print("the  number is divisible by 10")
# else:
#     print("the no is not divisible by 10")
# print('thank you')



#wap to chek even or odd
# num=eval(input("enater a no :" ))
# if num%2==0:
#     print(f'{num} is a even number')
#     print("the  number is even")
# else:
#     print("the no is odd")
# print('thank you')

# wap 
fullname=input("enter a full name:  ")
if len(fullname.split())==3:
    print("submitted")
else:
    print("please enter a full name")
    