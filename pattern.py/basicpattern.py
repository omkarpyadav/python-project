# # for i in range(5):
# #     print("*",end='')
    
    
# # for i in range(5):
# #     for j in range(5):
# #         print("*",end="")
# #     print()

# # n=int("enter a row: ")
# # n=5
# # for i in range(n):
# #     for j in range(n):
# #         if and :
# #             print("=",end='')
# #         else:
# #             print("*",end='')
# #     print()

# n=int(input("enter a ro: "))
# for row in range(0,n):
#     for col in range(0,n):
#         if row==col or row==0 or col==n-1:
#             print("*",end="")
#         else:
#             print(end=" ")
# #     print()   

# for i in range(1,6):
#     for j in range(1,6):
#         print("*",end="")
        
#     print()

# for i in range(1,6):
#     for j in range(1,6):
#         if i==j:
#             print("*",end='')
#         else:
#             print(" ",end='')
#     print()

for i in range(1,6):
    for j in range(1,6):
        if i==j or i+j==6 :
            print("*",end='')
        else:
            print("*",end='')
    print("*")
