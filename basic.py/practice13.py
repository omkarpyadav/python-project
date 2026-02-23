# #wap =>reverse
# name='raj'
# rev=""
# for char in name:
#     rev=char+rev
# print(rev)

# # how to iterate using while loop
# name="raj"
# index=0
# while index<len(name):
#     print(name[index])
#     index=index+1
    
    
# #revese raj using while loop
# name="raj"
# rev=""
# index=0
# while index<len(name):
#     print(name[index])
#     rev=name[index]+rev
#     index=index+1
# print(rev)


# num=[3,9,45,12,89,24,67,36,90,60,8,20]
# #iterate numner which is divisable by 3 and 4
# for i in num:
#     if i%3==0 and i%4==0:
#         print(i)
        
emp={101:{'name':'harish','exp':4,'salary':70000},102:{'name':'harish','exp':2,'salary':50000},
103:{'name':'rahul','exp':1,'salary':20000},104:{'name':'jay','exp':5,'salary':30000}}
for emp_id,emp_info in emp.items():
    sal=emp[emp_id]['salary']
    if sal<40000 or emp[emp_id]['exp']<3:
        inc=sal*10/100
        new_sal=sal+inc
        emp[emp_id][sal]=new_sal   
         
print(emp)
    
    
# numbers=[12,34,45,34,43,344,345,567,89]
# print(35 in numbers)
# print(12 in numbers)
# print(30 not in numbers)


# batch1278=['kunal kale','rahul bhagat','vishal butle','vijay chopade','patik tope']
# batch1285=['bhushan patil','rahul bhagat','vishal butle','vijay chopade','patik tope','varun sardesai']
# li=[]
# for name in batch1278:
#     if name in batch1285:
#         li.append(name)
# print(li)

