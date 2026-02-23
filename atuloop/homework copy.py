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


class car:
    def __init__(self, brand, color, year, price):
        self.brand = brand
        self.color = color
        self.year = year
        self.price = price

s1=car("bmw","black",2023,"1.3cr")

print(s1)
print(type(s1))
print(id(s1))

