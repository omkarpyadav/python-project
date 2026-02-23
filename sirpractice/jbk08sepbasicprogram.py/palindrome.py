# WAP TO CHECK THE NUMBER IS PALINDROME OR NOT
# n=int(input("enetr a number: "))
# rev=""
# while(n>0):
#     a=n%10
#     rev=rev*10-a
#     n=n/10


# alternate solution
n1 = int(input("Enter a number: "))

def checkpalindrome(n):
    n2 = reversenumber(n)
    if n == n2:
        print("Palindrome")
    else:
        print("Not Palindrome")

def reversenumber(n):
    rev = 0
    while n > 0:
        a = n % 10     
        rev = (rev * 10) + a
        n = n // 10
    return rev

checkpalindrome(n1)
    
# wap to find absolute difference
# WAP to check the number is prime or not 
# num = int(input("Enter a number: "))

# if num <= 1:
#     print("Not Prime")
# else:
#     for i in range(2, num):
#         if num % i == 0:
#             print("Not Prime")
            
#         else:
#             print("Prime")
            
# ==========================================================
# alternative method
# n=int(input("eneter a number: "))
# def checkprimenumber(n):
#     for i in range(2,n):
#         if(n%i==0):
#             return False
#         else:
#             return True
        
# checkprimenumber(n)
        
# def reversenumber(n):
#     rev = 0
#     while n > 0:
#         a = n % 10     
#         rev = (rev * 10) + a
#         n = n // 10
#     return rev
#wap to check number is twisted prime number or not
# def checkprimenumber(n):
#     for i in range(2,n):
#         if(n%i==0):
#             return False
#         else:
#             return True
# checkprimenumber(n)
# eg
# =>twisted prime number means the original number and 
# reverse number both are prime numbers
# def checkprimenumber(n):
#     for i in range(2,n):
#         if(n%i==0):
#             return False
#         else:
#             return True
        
# def reversenumber(n):
#     rev = 0
#     while n > 0:
#         a = n % 10     
#         rev = (rev * 10) + a
#         n = n // 10
#     return rev

# WAP a program to calculate the power of number
# wap  a program to print digit in word
# wap to count a digit a number
# write a program to check the number is a special number or not