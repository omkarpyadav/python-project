'''
Docstring for methods

function inside a class is called method 
there are three types of methiods 
!.instance method
2.class method
3 .3static method
'''


class sum:
    def readvalue(self):
        print(id(self))
        self.a=int(input("enter a number a: "))
        self.b=int(input("enter a number b: "))
        
    def operation(self):
        self.c=self.a+self.b
        
    def display(self):
        print(f'value of a is {self.a}')
        print(f'value of b is {self.b}')
        print(f'value of c is {self.c}')
        
        
s1=sum()
s2=sum()
s3=sum()
print(id(s1))
s1.readvalue()
s1.operation()
s1.display()
# print(sum.a)