# WAP to find the sum of all numbers from 1 to 10
# sum=0
# for i in range(23,30):
#     sum=sum+i
# print(sum)        


# def add(num,num2):
#     sum=0
#     for i in range(num,num2+1):
#         sum+=i
#     return sum
# print(add(23,29))

# WAP to find the sum of odd numbers from 1 to 10
# def oddadd(num,num2):
#     sum=0
#     for i in range(num,num2+1):
#         if i%2!=0:
    
#             sum+=i
#     return sum
# print(oddadd(50,66))


# WAP to find the sum ofall evan and odd numbers from range
# def evenodd(num,num2):
#     essum=0
#     odsum=0
#     for i in range(num,num2+1):
#         if i%2!=0:
#             odsum+=i
            
#         else:
#             essum+=i
#     return f'{essum}',f'{odsum}'
# print(evenodd(50,66))
        
# write a program to find the sum of all numbers present in list
# def listsum(l):
#     sum=0 
#     for i in l:
#         sum=sum+i
#     return f'sum of no in list{sum}'
    
# print(listsum([1,2,3,4,5]))

# display totoal numbers of elements also with sum

# print("total elements in taht list={ele} and sum is {5}")
# def countsum(l):
#     sum=0 
#     count=0
#     for i in l:
#         count=count+1
#         sum=sum+i
#     return   f'total element count{count},sum of no in list{sum}'
    
# print(countsum([1,2,3,4,5]))

# find the length of instagram 
# a="instagram"
# def length(s):
#     count=0
#     for i in s:
#         count=count+1   
#     return f' the length of instgram   {count}',len(s)==count
    
# print(length(a))


# WAP to find the maximun and mininum numbers in list using only loops
# (without using max() or min()).
l=[5,34,-78,99,33,66,11]
# maximum_no=0
# minimum_no=0
# for i in l:
#     if 
    
    
# def findmax(l):
#     mx=l[0]
#     mn=l[0]
#     for i in l:
#         if i>mx:
#             mx=i
#         if i<mn:
#             mn=i
            
            
#     return mx,mn
    
# print(findmax(l))


#  find total numbers of vowels in yor name
def vowles_find(name):
    count=0
    for i in name:
        if i in "aeiouAEIOU":
            count=count+1
            print(i,end="")
    return count
            
print(vowles_find("omkar"))

#  write a program to reverse a string using a loop 
# s="instagram"
# rev=""
# for i in s:
#     rev=i+rev
# print(rev)

# s="instagram"
# def reverse(name):
#     rev=""
#     for i in name:
#         rev=i+rev
#     return rev
# print(reverse(s))