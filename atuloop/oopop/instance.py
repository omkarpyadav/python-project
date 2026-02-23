# class employee:
#     def __init__(self):
#         self.name=input("enter a number:")
#         self.age=int(input("enter a age:"))
#         self.empid=int(input("enter a empid:"))
        
# s1=employee()
# s2=employee()
# s1.name="omkar"
# print(s1.__dict__)
# print(s2.__dict__)


# for k,v in s1.__dict__.items():
#     print("{}-->{}".format(k,v))



# class level data members



class employee:
    company_name="tata"
    def __init__(self):
        self.name=input("enter a number:")
        self.age=int(input("enter a age:"))
        self.empid=int(input("enter a empid:"))
        employee.company_name="infosyis"
        
s1=employee()
s2=employee()
print(s1.company_name)
print(employee.company_name)


# s1.name="omkar"

# print(s1.company_name)
# print(s1.__dict__)
# print(s2.__dict__)
print(s1.__module__)
print(s1.__class__)