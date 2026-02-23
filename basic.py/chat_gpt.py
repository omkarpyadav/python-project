# employees = {
#     "Alice": 75,
#     "Bob": 38,
#     "Charlie": 92,
#     "Diana": 45
# }
# for name,marks in employees.items():
#     if marks>=50:
        
#         print(name)
        
# products = {
#     "Laptop": 850,
#     "Phone": 650,
#     "Tablet": 300,
#     "Headphones": 150,
#     "Monitor": 400
# }
# for product_name,price in products.items():
#     if price>=500:
#         print(product_name)


# Given a dictionary where each student's marks in 3 subjects are stored as a list:

# students = {
#     "Amit": [65, 70, 80],
#     "Sneha": [45, 39, 72],
#     "Raj": [55, 60, 58],
#     "Priya": [90, 85, 92]
# }

# for name,marks in students.items():
#     if all(m>=40 for m in marks):
#         print(name)
        
# Average Marks of Students Above a Threshold
# student= {
#     "Anita": [78, 82, 69],
#     "Vivek": [56, 64, 72],
#     "Meena": [90, 88, 95],
#     "Kiran": [35, 40, 38]
# }
# for name,marks in student.items():
#     avg=sum(marks)/len(marks)
#     if avg>=70:
#          print(name) 

# Cube of Odd Numbers from 5 to 15 and present in list
# l=set()
# for i in range(5,16,2):
#     cube=i**3
#     l.add(cube)
# print(l)

# #  List of Tuples (Number, Square) for Numbers 1–5
# square=[(num,num**2) for num in range(1,6)]
# print(square)

# # Multiples of 3 Between 1–30
# multiple=[ num for num in range(1,30)if num%3==0]
# print(multiple)

# word="programming"
# vowles=[ch for ch in word if ch in "aeiou"]
# print(vowles)

#  List of Cubes of Even Numbers 2–10
# l=[]
# for i in range(2,20,2):
#     cube=i**3
#     l.append(i)
# print(l)

# or
# cube=[num**3 for num in range(2,10)]
# print(cube)

#  List of Tuples (Number, Square, Cube) from 1–5
# t=[(num,num*2,num**3) for num in range(1,6)]
# print(t)


# # Common Elements in Two List
# list1 = [1, 2, 3, 4, 5]
# list2 = [4, 5, 6, 7, 8]
# common =[x for x in list1 if x in list2]
# print(common)

# #  Create a Dictionary from Two List

# names = ["Amit", "Sneha", "Raj"]
# marks = [78, 82, 69]
# students={names:marks for names,marks in zip(names,marks)}
# print(students)


#  Reverse Each Word in a Sentence
# sentence = "python is fun"
# word=[i[::-1] for i in sentence.split()]
# print(word)

#  Extract Only Consonants from a Word
# word='programming'
# consonants=[ch for ch in word if ch not in 'aeiou']
# print(consonants)

# 1. Squares of Numbers Divisible by 3 (1–30)
# l=[]
# for i in range(1,30):
#     if i%3==0:
#      l.append(i)
# print(l)

#  1. Squares of Numbers Divisible by 3 (1–30)
# l=[]
# for i in range (1,100):
#     if i %4==0:
#         l.append(i)
# print(l)
        
    # Create List of (Number, Even/Odd) Tuples (1–10)
    
#  Create Dictionary of Numbers and Their Cubes (1–5)
cube={num:num**3 for num in range(1,6)}
print(cube)

print(list(range(1,6,1)))

for i in range(10):
    print('hello')
    