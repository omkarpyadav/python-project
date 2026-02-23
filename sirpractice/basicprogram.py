
# print square of each digit number
# num = int(input("enter a num: "))
# square = num * num
# print(square)

# print the cube of each digit number
# num = int(input("enter a num: "))
# cube=num**3
# print(cube)

# print a square of even digit number
        
# num = input("enter a num: ")
# for i in num:
#     d = int(i)
#     if d % 2 == 0:
#         print(d*d)   # square of even digit
#     else:
#         print("the odd")
        
        
# print a cube of even digit number     
# num = input("enter a num: ")
# for i in num:
#     d = int(i)
#     if d % 2 == 0:
#         print(d**3)   # square of even digit
#     else:
#         print("the odd")
        
        
# print the sum of digit of numbers
# num=input("enetr a numbers: ")
# sum=0
# for i in num:
#     d=int(i)
#     sum=sum+d
# print(sum)
# print the product of digit of numders
# num=input("enetr a numbers: ")
# mul=1
# for i in num:
#     d=int(i)
#     mul=mul*d
# print(mul)
# print the sum of odd digit of numbers

# num=input("enter a number: ")
# sum=0
# for i in num:
#     d=int(i)
#     if d%2!=0:
#         sum=sum+d
# print(sum)

# print the product of even  digit of numders
# num=input("enetr a even number")
# mul=1
# for i in num:
#     d=int(i)
#     if d%2==0:
#         mul=mul*d
# print(mul)
         

# print the sum of even digit of numbers
# num=input("enter a even numbers")
# sum=0
# for i in num:
#     d=int(i)
#     if d%2==0: 
#        sum=sum+d
# print(sum)
#  print the product of odd  digit of numders
# num=input("Enter a  produt of odd number:")
# mul=1
# for i in num:
#     d=int(i)
#     if d%2!=0:
#         mul=mul*d
# print(mul)
    


# print number in reverse       
# num=input("enter a num: ")
# rev=" "
# for i in num:
#     rev=i+rev
# print(rev)
n1=1234;
n2=int(n1)
rev=""
while(n2>0):
    a=n2%10
    print(a)
    n2=n2//10
    print(n2)
    
print(rev)