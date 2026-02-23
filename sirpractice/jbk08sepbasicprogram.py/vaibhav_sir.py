# num=eval(input("enter a number: "))
# if num>10:
#     print ("is greater than 10")
# print("coading continue")

# num=eval(input("num: "))
# if num>10:
#     print(f'{num} is greater than 10')
# else:
#     print("")
# wap to check no is even or odd
# num=int(input("enetr a number:"))
# if num%2==0:
#     print(f'{num}the number is even')
# else:
#     print(f'{num} the number is odd')
    
# voating eligiblaity
# age=int(input("enetr a age:"))
# if age>=18:
#     print(f'{age}eligibale to vote')
# else:
#     print(f'{age} not eligibale to vote')
    
# maxinum of two number
# num1=eval(input("enetr a no 1: "))
# num2=eval(input("enetr a no 2: "))
# if num1>num2:
#     print(f'{num1} is greater than {num2}')
# else:
#     print(f'{num2} is greater than {num1}')


# def voating(age):

#     if age>=18:
#         print(f'{age} eligibale to vote')
#     else:
#         print(f'{age} not eligibale to vote')
        
# voating(50)

# def maximunm(num1,num2):

#     if num1>num2:
#         print(f'{num1} is greater than {num2}')
#     else:
#         print(f'{num2} is greater than {num1}')

# maximunm(20,30)

# def evenodd(num):
 
#     if num%2==0:
#         return f'{num}the number is even'
#     else:
#         return f'{num} the number is odd'
        
# print(evenodd(45678))


# def result(marks):
#     if marks>=40:
#         return f'{marks} pass'
#     else:
#         return f'{marks} fail'
    
# print(result(70))

# positive negative zero using if elif condition
# num=int(input("enetr a number: "))
# if num>0:
#     print("the num is positive")
# elif num<0:
#     print("the no is negative")
# else:
#     print("the number is equal to zero")
    
    
# using function 
# def positve_negative_number(num):
#     if num>0:
#         return "the num is positive"
#     elif num<0:
#         return "the no is negative"
#     else:
#         return"the number is equal to zero"
    
# print(positve_negative_number(678))

# wap =

# num=int(input("enetr a number: "))
# if num%3==0 and num%5==0 :
#     print(f'{num} is divisable by three and five')
# elif num%5==0:
#     print(f'{num} is divisable by five') 
# elif num%3==0 :
#     print(f'{num} is divisable by  three')    
# else:
#     print(f'{num} not divisable by 3 and 5')
    
    
# def divisablebythreeandfive(num):
#     if num%3==0 and num%5==0 :
#         return f'{num} is divisable by three and five'
#     elif num%5==0:
#         return f'{num} is divisable by five'
#     elif num%3==0 :
#         return f'{num} is divisable by  three'   
#     else:
#         return f'{num} not divisable by 3 anreturn'
    
    
# # print(divisablebythreeandfive(5678))


    
# def gradecalculator(marks):
#     if marks>=90 :
#         return f'{marks} congurlations you are passed with A+ grade'
#     elif marks>=75:
#         return f'{marks} congurlations you are passed with b grade'
#     elif marks>=60 :
#         return f'{marks} congurlations you are passed with c grade'
#     elif marks>=59 :
#         return f'{marks} congurlations you are passed with  '   
#     else:
#         return f'{marks} you failed'
    
# print(gradecalculator(75))


# atm withdraeal
# balance=int(input("enetr a balance: "))
# withdral_balance=int(input("enter a withdral amount: "))
# if balance>=withdral_balance:
#     print(f'{balance-withdral_balance} remaning amount')
# else:
#     print("Insufficant balance")
    
    
# login system
# store a username and password .take th einput form user .if both  
# mathch ,print login successfully else "invalid credentilas"
# Simple Login System


# username = input("Enter username: ")
# password = input("Enter password: ")


# my_username = "omkar"
# my_password = "12345"

# if username == my_username and password == my_password:
#     print("Login successfully ")
# else:
#     print("Invalid credentials ")


price=int(input("enetr a price: "))
if price>=5000:
    discount_price=((price*20)/100)
    total_bill=price-discount_price
    print(total_bill)
elif price>=2000:
    discount_price=((price*10)/100)
    total_bill=price-discount_price
    print(total_bill)
else:
    print("no discount")