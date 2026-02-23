'''
init is also known as constructor
it is one doecial kind of method

'''

class demo:
    def __init__(self,a,b,c):
        print("inside init method")
        print("attribute of self :",id(self))
        self.attribute1=a
        self.attribute2=b
        self.attribute3=c
        print(self.attribute1)
        print(self.attribute2)
        
        
print("object creation ")
obj1= demo(10,20,30)
print("we are outside of class")
print("address of object",id(obj1))

print(obj1.attribute1)