class person: 
    def __init__(self,name,address):
        self.name=name
        self.address=address

class student(person): 
    def __init__(self,name,address,roll_no,marks):
        super().__init__(name,address)
        self.roll_no=marks
        self.marks=marks
        
class scholarship(student): 
    def __init__(self,name,address,roll_no,marks):
        super().__init__(name,address,roll_no,marks)
       
    def check_eligible(self):
        if self.marks>=80:
            print("eligible for scholrship")
            
        else:
            print("not eligible")
        
s1=scholarship("omkar","pune",55,90)
s2=scholarship("yash","pune",45,50)
print(s1.name)
print(s1.marks)
print(s1.address)
print(s1.roll_no)
print(s2.name)
print(s2.marks)
print(s2.address)
print(s2.roll_no)
s1.check_eligible()
s2.check_eligible()