# class method
class employee:
    @classmethod
    def getcompanyname(cls):
        employee.cname="infosys"
        employee.addr="hyd"
        
    def getempdat(self):
        self.ename=input("enter a name:")
        self.eno=int(input("enter a number: "))
        
        
    def displayger(self):
        # employee.getcompanyname()
        self.getcompanyname()
        print("employee emp name:{}".format(self.ename))
        print("employee name:{}".format(self.eno))
        print("emloyee company name: {}".format(employee.cname))
        print("emloyee company name: {}".format(employee.addr))
        
# employee.getcompanyname()
e1=employee()
e1.getempdat()
e1.displayger()
print("="*50)
e2=employee()
e2.getempdat()
e2.displayger()
print(e1.__dict__)