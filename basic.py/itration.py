student=('omkar',"yash","op","sam")
for name in student :
 print(name)
 print("tere bapp ka nam")
print("the end")


name="omkar"
for char in name:
    print(char)
    
    
details={'name':'omkar','age':24,'city':'parbhani'}
for i in details :
    print(i)
    print(details[i])
    
details={'name':'omkar','age':24,'city':'parbhani'}
for i in details.values():
    print(i)
    
details={'name':'omkar','age':24,'city':'parbhani'}
for i in details:
    print(i)
    
    
result={1:56,2:45,3:78,4:98}
for roll in result:
    print(roll)
    
result={1:56,2:45,3:78,4:98}
for per in result.values():
    print(per)
    
result={1:56,2:45,3:78,4:98}
for t in result.items():
    print(t)
    
result={1:56,2:45,3:78,4:98}
for roll,per in result.items():
    print(f'{roll}=>{per}%')