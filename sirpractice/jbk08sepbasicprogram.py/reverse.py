# n1=1234
# n2=int(n1)
# rev=0
# while(n2>0):
#     a=n2%10
#     # print(a)
#     rev=rev*10+a
#     n2=n2//10
#     # print(n2)
    
# print(rev)

num=int(input("enetr a number: "))
rev=0
temp=num
while (num>0):
    a=num%10;
    rev=(rev*10)+a
    num=num//10

print(rev)
if temp==rev:
    print("no is a palindrome number")
else:
    print("no is not  a palindrone")

