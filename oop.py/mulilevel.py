# class c1:
#     def getA(self):
#         self.a=10
        
# class c2(c1):
#     def getb(self):
#         self.b=100
        
        
# class c3(c2):
#     def getc(self):
#         self.getb()
#         self.c=20
# o3 = c3()
# # o3.getA()
# o3.getc()

# print(o3.c)



class Grandparent:
    def showA(self):
        self.a = 10
        print("A =", self.a)

class Parent:
    def showB(self):
        self.b = 20
        print("B =", self.b)

class Child(Parent,Grandparent):
    def showC(self):
        self.c = 30
        print("C =", self.c)

# Create object of Child class
obj = Child()

# Access methods from all levels
obj.showA()
obj.showB()
obj.showC()
