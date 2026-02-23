class car :
    def __init__(self,window,door,enginetype):
        self.window=window
        self.door=door
        self.enginetype=enginetype
        
    def driving(self):
        print("car is used for driving")
        
class audi(car):
    def __init__(self,window,door,enginetype,houesepowr):
        super().__init__(window,door,enginetype)
        self.houesepowr=houesepowr
        
    def selfdriving(self):
        print("audi is a self drive car:")
        
audi90=audi(4,6,"pterol",2800)
c1=car(4,8,"disel")
print(audi90.window)
print(c1.__dict__)
audi90.selfdriving()
        