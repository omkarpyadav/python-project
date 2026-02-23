# decorator
'''
decetor is a special function that along us to add new
functionality to another function 
without changing its original port

we use @ symbol to  befor function name to aPPLY decorator


'''
# def deco(fun):
#     def inner():
#         fun()
#         print('helllo')
#     return inner
# @deco
# def printer():
#     print("hello")
#     print("hello")
# printer()

# def uppercase(fun):
#     def inner():
#         result=fun()
#         return result.upper()
#     return inner
# @uppercase
# def fullname():
#     fn=input("fname: ")
#     mn=input("mname: ")
#     ln=input("lname: ")
#     return'{fn} {mn} {ln}'
# print(fullname())




# def deco(fun):
#     def inner(n1,n2,n3): 
#         result=fun(n1,n2)
#         return result+n3
#     return inner
# @deco
# def add(n1,n2):
#     return n1+n2

# print(add(3,4,9))





def login(fun):
    def inner():
        username=input("eneter usename: ")
        password=input("enter password: ")
        if username=="omkar" and password==1234:
            fun()
        else:
            print('invalid username and password')
    return inner

@login
def dashborad():
    print("welcome to the kiran acedamy")
    
@login
def attendance():
    print("welcomw to the attendence page")
    
dashborad()    
attendance()