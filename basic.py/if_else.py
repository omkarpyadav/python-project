# # create a dict to rep SP
# a={}
# product_mrp={'a':50,'b':100,'c':150,'d':80}
# for name,price in product_mrp.items():
#     dp=price*(10/100)
#     sp=price-dp
#     a[name]=sp
# print(a)

# # create a dict to update
# product_mrp={'a':50,'b':100,'c':150,'d':80}
# for name,price in product_mrp.items():
#     dp=price*(10/100)
#     sp=price-dp
#     a[name]=sp
# print(a)

# emp={'kunal kale':5000,'om bhoyar':60000,'rahul bhagat':40000,'sagar patil':30000}
# for name,salary in emp.items():
#     increament=salary*(25/100)
#     total_incre=salary+increament
#     emp[name]=total_incre
# print(emp)    


# 35% =>sal<50000
# emp={'kunal kale':50000,'om bhoyar':60000,'rahul bhagat':40000,'sagar patil':30000,'harish kokate':45000}
# for name,salary in emp.items():
#     if salary<50000:
#         increament=salary*(35/100)
#         total_incre=salary+increament
#         emp[name]=total_incre
# print(emp)

# increament  sal=<50000   sa2>50000

emp={'kunal kale':50000,'om bhoyar':60000,'rahul bhagat':40000,'sagar patil':30000,'harish kokate':45000}
for name,salary in emp.items():
    if salary>=50000:
        increament=salary*(10/100)
        total_incre=salary+increament
        emp[name]=total_incre
    else :
        increament=salary*(20/100)
        total_incre=salary+increament
        emp[name]=total_incre
        
print(emp)