# # # return count a number
# # # def countdidit(num):
# # #     count=0
# # #     while(num>0):
# # #         a=num%10
# # #         count=count+1
# # #         num=num//10
# # #     return count

# # # print(countdidit(123))

# # # return count a number
# # def countdidit(num):
# #     count=0
# #     if num<0:
# #         num=num*-1
# #     while(num>0):
# #         a=num%10
# #         count=count+1
# #         num=num//10
# #     return count

# # # print(countdidit(-123))
# # # print(countdidit(123))


# # # check armstrong number:
# # def checkarmstrong(num):
# #     power=countdidit(num)
# #     sum=0
# #     temp=num
# #     while(num>0):
# #         base=num%10
# #         sum=sum+(base**power)
# #         num=num//10
# #     if(temp==sum):
# #         print("number is armstrong")
# #     else:
# #         print("not answred")
        
# # # print(checkarmstrong(153))

# # # write a function to print armstrong number from 1to 500
# # def checkarmstrong_2(num):
# #     power=countdidit(num)
# #     sum=0
# #     temp=num
# #     while(num>0):
# #         base=num%10
# #         sum=sum+(base**power)
# #         num=num//10
# #     if(temp==sum):
# #         return True
# #     else:
# #         return False
        
# # def printcheckarmstrongnumber():
# #     for i in range(1,501):
# #         r=checkarmstrong_2(i)
# #         if(r==True):
# #             print(i)
            
# # # printcheckarmstrongnumber()         

# # def printcheckarmstrongnumber_2(num):
# #     for i in range(1,num+1):
# #         r=checkarmstrong_2(i)
# #         if(r==True):
# #             print(i)

# # n = int(input(" limit: "))
# # printcheckarmstrongnumber_2(n)     

# # # print a factoral numbers   


# def factorialnumber(num):
#     mul=1
    
#     for i in range(1,num+1):
#         mul=mul*i
#     return mul
# # print(factorialnumber(5))


def factorialnumber2(num):
    fact=1
    k=1
    while(k<=num):
        fact=fact*k
        k=k+1
    return fact
# # factorialnumber2(10)

# # write a function to print the fatorial of numbers from 1 to 10

# def printfactorialnumber(n1,n2):
#     for i in range(n1,n2+1):
#         r=factorialnumber(i)
#         print(f'{i}=',r)
# printfactorialnumber(1,10)


# # wa function to print sum of factorial of digit of numbers
# num=eval(input("enter a num:"))
# b=0
# while(num>0):
#     a=num%10
#     b=(b*10)+a
#     num=num//10
# print(b)




# write a function to return sum of factorial of digit of a number

def factorialsum(num):
    sum=0
    while(num>0):
        a=num%10
        r=factorialnumber2(a)
        print(r)
        sum=sum+r
        num=num//10
    return sum
        
# print(factorialsum(153))
# # wap to chek number is a special number
# # num=145
# total=1!+4!+5!
# =1+24+120
# =145

# write a function to check special number

def checkspecialnumber(num):
    r=factorialsum(num)
    if(num==r):
        print("special number")
    else:
        print("not special")
