# def pattern():
#     for r in range(5):
#         for c in range(5):
#             print("*",end='')
#         print()
        
# pattern()

# def pattern2():
#     for r in range(5):
#         for c in range(1,6):
#             print(c,end=' ')
#         print()
        
# pattern2()



# def pattern3():
#     for r in range(1,6):
#         for c in range(1,6):
#             print(r,end=' ')
#         print()
        
# pattern3()


# def pattern4():
#     code=65
#     for r in range(5):
#         code=65
#         for c in range(5):
#             print(chr(code),end=' ')
#             code=code+1
#         print()
        
# pattern4()

# def pattern5():
  
#     for r in range(5):

#         for c in range(5):
#             if(c==2):
#                 print("$",end=' ')
#             else:
#                 print("*",end=" ")
            
#         print()
        
# pattern5()


# def pattern6():
#     for r in range(5):
#         for c in range(5):
#             if(r==2):
#                 print("$",end=" ")
#             else:
#                 print("*",end=" ")
#         print()  
    
# pattern6()

# def pattern7():
#     for r in range(5):
#         for c in range(5):
#             if(c==r):
#                 print("$",end=" ")
#             else:
#                 print("*",end=" ")
#         print() 
# pattern7()

# def pattern7():
#     for r in range(1,6):
#         for c in range(1,r+1):
            
#                 print("*",end=" ")
#         print() 
# pattern7()

# def pattern8():
#     for r in range(1,6):
#         for c in range(1,r+1):
            
#                 print(c,end=" ")
#         print() 
# pattern8()

def pattern9():
    code=65
    for r in range(1,6):
        code=65
        for c in range(1,r+1):
            print(chr(code),end=' ')
            code=code+1
        print()
        
pattern9()

def pattern10():

    sp=5
    for r in range (1,6):
        for k in range(1,(sp-r)+1):
            print(" ",end=" ")
        for c in range(1,r+1):
            print("*",end=" ")
        print()
        
pattern10()

def pattern11():
    
    sp=5
    for r in range (1,6):
        for k in range(1,(sp-r)+1):
            print("",end=" ")
        for c in range(1,r+1):
            print("*",end=" ")
        print()
        
pattern11()