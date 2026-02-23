# upper()=>convert the string into uppercase
name="omkar yadav"
print(name.capitalize())
print(name)
print(name.upper())
# capatilize()=>the first letter is capatilize
class_name="the kiran academy"
result=class_name.capitalize()
print(result)
#lower=>convert the string into lowercase
word="THE KING OF JUNAL IS LION"
print(word.lower())
# title=>first letter of each word in uppercase
name="omkar pramod yadav"
print(name.title())
# index=> it will return index number
name="omkar pramod yadav"
print(name.index("p")) 
#count=>how many char present in string
print(name.count("r"))
# isalpha=>it is udes to check alphata in givrn string or not 
z="okkka324"
print(z.isalpha())
# isnumeric=>it is udes to check numeric  in givrn string or not 
z="okkka324"
print(z.isnumeric())
# replace=replaces any character or word in given string
x="welcome to kiran by java"
print(x.replace("kiran by java","java by kiran"))
# istitle=it return boolean join
# it check the first letter of a each string
name="Omkar Pramod Yadav"
print(name.istitle())
# center=>is a string method used to align text by placing it in the center
text = "Python"
print(text.center(20,"-"))
# expandtabs()=>
name = "omkar\tyadav"            
print(name.expandtabs())     
print(name.expandtabs(2))
# find=>find() is a string method that searches for a substring inside a string
text = "Python programming"
print(text.find("pro"))        
print(text.find("Java"))      
print(text.find("o", 5, 12))  
# strip=>remove whitespaces from start and end of the string
print("   hello   ".strip())  
print("world".strip())  
print("python".strip())   
print(" ".strip())
print("------".strip())
y="HelloWorld"
print(y.ljust(10,"-"))
print(y.rjust(10,"."))
# lstrip()=>strip from the left
x="--------helloooo----"
print(x.lstrip("-"))  
# rstrip()=>strip from the right
print(x.rstrip("-"))
# strip()=>strip from bith side
print(x.strip("-"))
