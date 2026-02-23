# # print("hello")


# # class Simpleinterst : pass

# # print("="*50)
# # s=Simpleinterst()

# # s.p = float(input("Enter Principal: "))
# # s.r = float(input("Enter Rate of Interest: "))
# # s.t = float(input("Enter Time (in years): "))

# # s.si=(s.p*s.r*s.t)/100
# # s.total=s.si+s.p

# # print(s.__dict__)


# class areaparameter: pass

# s=areaparameter()

# print("="*50)
# s.r=float(input("enter a radius: "))

# s.a=3.14*s.r*s.r
# s.p= 2*3.14*s.r
# print(s.a)
# print(s.p)

# print(s.__dict__)


# class Employee:
#     def __init__(self):
#         self.eid = int(input("enter a no: "))    # instance data member
#         self.name =  str(input("enter a name: "))   # instance data member
#         self.salary = int(input("enter a salary: "))  # instance data member

#     def display(self):
#         print("ID:", self.eid)
#         print("Name:", self.name)
#         print("Salary:", self.salary)

# # creating objects
# e1 = Employee()
# e2 = Employee()

# # accessing instance data members
# e1.display()
# e2.display()

# print(e1.__dict__)

# for k,v in e1.__dict__.items():
#     print("{}---->{}".format(k,v))



class Employee:
    city="pune"
    crs="python"
    def __init__(self):
        self.eid = int(input("enter a no: "))    # instance data member
        self.name =  str(input("enter a name: "))   # instance data member
        self.salary = int(input("enter a salary: "))  # instance data member

    def display(self):
        print("ID:", self.eid)
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("city:",Employee.city)
        print("city:",Employee.crs)


# creating objects
e1 = Employee()
# e2 = Employee()

# accessing instance data members
e1.display()
# e2.display()
e1.city="mumbai"
print(e1.__dict__)

# for k,v in e1.__dict__.items():
#     print("{}---->{}".format(k,v))