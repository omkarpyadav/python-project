# 
# print(list(range(1,6,1)))

# for i in range(10):
#     print('hello')
    
    
# result={}
# for i in range(3):
#     name=(input("enter your name: "))
#     per=eval(input('enter yur percentage: '))
#     result[name]=per
# print(result)


# employe data store a dictionary name as a key and salary as value


# one_plus={}
# num=eval(input(''))
# for i in range(num):
# model=input("model: ")
# ram=input("ram: ")
# color=input("color: ")
# price=input("price: ")
# one_plus[model]={'ram':ram,'Color':color,'Price':price}
# print(one_plus)



# num=eval(input('enter a no:'))
# for i in range(1,11):
#     print(num,'*',i,'=',num*i)

# bill_unitdata={}
# name=(input('enetr a name: '))
# unit=eval(input('please enter  a unt : '))
# for 
# if unit<=100:
#     bill=unit*5
# elif unit<=300:
#     bill=unit*10
# else:
#     bill=unit*13

# print(bill)
    
    
bill_unitdata={'omkar':50,'yogesh':67,'somesh':78,'ramesh':89,'somesh':787}
bill_data={ }
for name, units in bill_unitdata.items():
    if units<=100:
        bill=units*5
    elif units<=300:
        bill=units*10
    else:
        bill=units*13
    bill_data[name]=bill
print(bill_data)



# bill_unitdata = {'omkar': 50, 'yogesh': 67, 'somesh': 787, 'ramesh': 89}

# bill_data = {}
# for name, units in bill_unitdata.items():
#     if units <= 100:
#         bill = units * 5
#     elif units <= 300:
#         bill = units * 10
#     else:
#         bill = units * 13
#     bill_data[name] = bill

# print(bill_data)