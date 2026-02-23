class c1:
    def getA(self):
        self.a=10
        return self.a
class c2(c1):
    def getB(self):
        self.b=20
        return self.b
class c3(c2):
    def getc(self):
        self.c=70
        return self.c
    def operation(self):
        self.getA()
        self.getB()
        self.getc()
        self.d= self.getA()+self.getB()+self.getc()
        print(self.d)
        
o3=c3()
o3.operation()
o3.getA()
print(o3.__dict__)
