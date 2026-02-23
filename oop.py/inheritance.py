class c1:
    def display1(self):
        print("c1  suduuujigh")
       
class c2(c1):
    def display2(self):
        self.display1()
        print("c2  suduuujigh")
        
c=c2()
# c.display1()
c.display2()