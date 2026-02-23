'''
wap to take a number and calculate the sum of its digit using loop
'''
# num=eval(input("enter a number: "))
# sum=0
# for i in num:
#     sum=sum+i
# print(sum)


# num=eval(input("enter a num: "))
# sum=0
# for i in str(num):
#     sum=sum+int(i)
# print(sum)


# wap to check if a given string is a palindrome or not

# num=int(input("enter a num: "))
# rev=0
# while(num>0):
#     a=num%10
#     rev=(rev*10)+a
#     num=num//10
# print(rev)

# word=input("enter a string: ")
# rev=''
# for char in word:
#     rev=char+rev
# if rev==word:
#     print("yes palindrome")
# else:
#     print("not palindrome")
    
    
    
#wap to find the frequancy of each character in a string (how many time each
# character occue) 

# word= input("enter a string: ")
# count_char={}


# for char in word:
#     if char in count_char:
#         count_char[char]=count_char[char]+1
#     else:
#         count_char[char]=1
        
# print(count_char)


# WAP to check wether to check whether a given number is prime or not

# num = int(input("Enter a number: "))

# if num > 1:
#     for i in range(2, num):
#         if num % i == 0:
#             print(num, "is not a prime number")
#             break
#     else:
#         print(num, "is a prime number")
# else:
#     print(num, "is not a prime number")

# def isprime(num):
#     for i in range(2,num):
#         if num%i==0:
#             return False
        
#     return True
# print(isprime(17))

# wap to print all prime number between 1 to n
# n=int(input("enter a num: "))
# prime_list=[]
# for num in range(2,n+1):
#     for i in range(2,num):
#         if num%i==0:
#             break
#     else:
#         prime_list.append(num)
# print(prime_list)


# wap to check whether a given number is perfect number or not
# num=int(input("enetr  a num: "))

# sum=0
# for i in range(1,num):
#     if num%i==0:
#         sum=sum+i
# if sum==num:
#     print("yes")
# else:
#     print("no")
    
    

# wap to check whether a given number is perfect number between 1 to n

n=int(input("enter N: "))

perfect_number=[]
for num in range(1,n+1):
    sum=0
    for i in range(1,num):
        if num%i==0:
            sum=sum+i
            
    if sum==num:
        perfect_number.append(num)
      
print(perfect_number)
