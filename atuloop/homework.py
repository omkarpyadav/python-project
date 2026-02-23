class fruit:
    def __init__(self, name, color, taste, weight):
        self.name = name
        self.color = color
        self.taste = taste
        self.weight = weight 
        
s1= fruit("apple","red","sweet",1)
print(s1)
print(type(s1))
print(id(s1))


class Education:
    def __init__(self, student_name, grade,subject ):
   
        self.student_name = student_name
        self.grade = grade               
        self.subjects = subject
        
s1= Education("omkar","A+","math")
print(s1)
print(type(s1))
print(id(s1))


class Book:
    def __init__(self, name, author, pages,  price):
     
        self.name = name
        self.author = author
        self.pages = pages
        self.price = price
        
        
s1= Book("javabykiran","kiran sir",100,"free")
print(s1)
print(type(s1))
print(id(s1))

class bus:
    def __init__(self, bus_number, capacity, book_seat, driver_name,bus_name):
        self.bus_number = bus_number
        self.capacity = capacity          
        self.book_seat = book_seat
        self.driver_name = driver_name
        self.bus_name = bus_name
        
        
s1= bus(6734,30,7,"raj","wagholi")
print(s1)
print(type(s1))
print(id(s1))
