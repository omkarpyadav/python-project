# higher oreder function
# filter function
# filter(fun,iterable)
numbers=[1,2,3,4,5,6,7,8,9,10]
def iseven(num):
    if num>4:
        return True
print(list(filter(iseven,numbers)))

numbers=[1,2,3,4,5,6,7,8,9,10]
print(list(filter(lambda num: num>4 ,numbers)))

numbers=[1,2,3,4,5,6,7,8,9,10]
print(list(filter(lambda num : num%2==0 ,numbers)))
# wap to filter a number of iterable which is
# divisable by 5
numbers=[4,5,9,10,7,15,8,15,25,89,75]
print(list(filter(lambda num: num%5==0,numbers)))

students=['kunal','vijay','arun','vishwanath','manoj',
          'ram','pravin','ajay','sujay','vaibhav']
print(list(filter(lambda char: len(char)==5,students)))

students=['kunal','vijay','arun','vishwanath','manoj',
          'ram','pravin','ajay','sujay','vaibhav']
print(list(filter(lambda name: name[0]=="v",students)))

students=['kunal','vijay','arun','vishwanath','manoj',
          'ram','pravin','ajay','sujay','vaibhav']
print(list(filter(lambda name: name[-3:]=="jay",students)))

result={'harish':30,'kshiij':78,'gauri':90,'bhavana':21,
        'sanjana':94,'sakshi':34,'supriya':67}
# filer print list of name failed student
print(list(filter(lambda name: result[name]<40,result)))
# for name,result in result.items():
#     filter
#     print(name) no work like that

emp={'harish':30000,'kshiij':78000,'gauri':90000,'bhavana':21000,
        'sanjana':94000,'sakshi':34000,'supriya':67000}
print(list(filter(lambda name: emp[name]>50000 and emp[name]<80000,emp)))


# map function 
numbers=[10,20,30,40,50,60]
print(list(map(lambda num : num+5,numbers)))


numbers=[10,20,30,40,50,60]
print(list(map(lambda num : num/2,numbers)))


students=['kunal','vijay','arun','vishwanath','manoj',
          'ram','pravin','ajay','sujay','vaibhav']
print(list(map(lambda name: name.upper(),students)))

# even and then print square

numbers=[1,2,3,4,5,6,7,8,9,10]
print(filter(lambda num: num%2==0,numbers))

print(list(map(lambda num:num**2,filter(lambda num: num%2==0,numbers))))

# those name last with jay and then uppercase

students=['kunal','vijay','arun','vishwanath','manoj',
          'ram','pravin','ajay','sujay','vaibhav']
print(list(map(lambda name: name.upper(),filter(lambda name: name[-3:]=="jay",students))))