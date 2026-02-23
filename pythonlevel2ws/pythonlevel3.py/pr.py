# num=int(input("enetr a number:"))
# a=num%10
# print(f'output is a {a}')
# num=num//10
# print(num)

# num=int(input("enter a number: "))
# sum=0
# while(num>0):
#     a=num%10
#     sum=sum+a
#     num=num//10
# print(sum)

# num=28

# for i in range(1,num+1):
#     if num%i==0:
#         print(i)


# num=int(input("enter a number: "))
# sum=0
# for i in range(1,num):
#     if num%i==0:
#         sum=sum+i
# if num==sum:
#     print(f'{num} is a prefect number')
# else:
#     print(f'{num} is not a perfect number')
    
# num=int(input("enter a number:"))
# factorial=1
# for i in range(1,num+1):
#     factorial=factorial*i
# print(factorial)    


# def fact(num):
#     ans =1
#     for i in range (1 , num+1):
#         ans=ans*i;
#     return ans;

# def sNum(num):
#     x=num;
#     add=0;
#     while(num>0):
#         a=num%10;
#         add=fact(a)+add;
#         num=num//10;
#     return x==add



# print(sNum(145));
# print(sNum(345));

# def fact(num):
#     ans=1
#     for i in range(1,num+1):
#         ans=ans*i
#     return ans

# def strongnumber(num):
    
#     add=0
#     while(num>0):
#         a=num%10
#         add=fact(a)+add
#         num=num//10
# if (add==num):



# def factorialnum(num):
#     result=1
#     for i in range(1,num+1):
#         result=result*i
#     return result

# def strongnumber(num):
#     total=0
#     x=num
#     while(num>0):
#         a=num%10
#         b=factorialnum(a)
#         total=total+b
#         num=num//10
#     if x==total:
#         print(f'{x} is a strong number')
#     else:
#         print(f'{x} is not a strong number')
    
    
# strongnumber(145)
# strongnumber(324)

# num=int(input("Enter a number: "))
# for i in range(2,num):
#     if num%i==0:
# #         print(f'{num} is a not prime number')
# #         break
# #     else:
# #         print(f'{num} is a prime number')
# #         break


# start=int(input("enter a starting"))
# end=int(input("enter a ending: "))
# for num in range(start,end+1):
#     for i in range(2,num):
#         if num%i==0:
#             break
#     else:
#         print(num) 
    
    
    
# def fact(num):
#     factorial=1
#     for i in range(1,num+1):
#         factorial=factorial*i
#     return factorial
# print(fact(5))


# def count(num):
#     total=0
#     while(num>0):
#         a=num%10
#         total=total+1
#         num=num//10
#     return total

# print(count(12345))
# print(count(4562738456))

# num=int(input("enter a number: "))
# sum=0
# while(num>0):
#     a=num%10
#     sum=sum+a
#     num=num//10
# print(sum)


# num=int(input("enter a number: "))
# rev=0
# while(num>0):
#     a=num%10
#     rev=(rev*10)+a
#     num=num//10
# print(rev)
