# num=eval(input("enter a number: "))
# sum=0
# for i in range(1,num):
#     if num%i==0:
#         sum=sum+i
        
# if sum==num:
#     print(f'{num} is perfect number: ')
# else:
#     print(f'{num} is not a perfect number')
        
        
num=eval(input("enter a number: "))
result=1

for i in range (1,num+1):
    result=result*i
print(result)