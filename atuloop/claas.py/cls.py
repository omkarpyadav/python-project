print("rtfgkjhgvhjkl")
class Employee:
    
    
    @classmethod
    def getcompanyname(cls):
        Employee.Ecity="pune"
        Employee.Ecomp="infosys"
    
    def getcompanydata(self):
        self.eno=int(input("enter a number:"))
        self.ename=input("enter a name")
        
    def displaydata(self):
        # Employee.getcompanyname()
        self.getcompanyname()
        print("employee no: ",self.eno)
        print("employee name:",self.ename)
        print("employee city:",Employee.Ecity)
        print("employee company:",Employee.Ecomp)
# main program

e1=Employee()
e2=Employee()
e1.getcompanydata()

print("="*50)

e2.getcompanydata()
e1.displaydata()
e2.displaydata()
print("========================================================")
e1.Ecity="ngp"
print(e1)
print(e1.__dict__)
print(e2.__dict__)
e1.Ecity="ngp"
print(e1)