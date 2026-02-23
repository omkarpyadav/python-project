'''
Create a parent class called Employee
Attributes:
name
salary
Method:
display_info() → prints name and salary
Create a child class called Developer that inherits from Employee
Additional attribute:
programming_language
Method:
display_role() → prints developer role and language
Create an object of Developer
Call both parent and child methods
'''

class Employee():
    def __init__(self,ename,esalary):
        self.ename=ename
        self.esalary=esalary
    def displayinfo(self):
        print("enter name of employee:",self.ename)
        print("enter salary of employee:",self.esalary)
        
class Devolper(Employee):
    def __init__(self,ename,esalary,language):
        super().__init__(ename,esalary)
        self.language=language
        
    def displaydeveloper(self):
        print("display developer:",self.language)
        
        
c1=Devolper("omkar",79799,"python")
c1.displaydeveloper()
c1.displayinfo()

