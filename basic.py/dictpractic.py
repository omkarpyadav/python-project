# TKA={'name':"rajesh",'salary':232332}
# print(TKA)
# placement_team={101:{'name':"rajesh",'salary':232332},102:{'name':'shanker','salary':67890}}
# print(placement_team)
# deparmet={'placemt':{101:{'name':'govind','salary':22567},102:{'name':'shanker','salary':67890}}
#           ,'faculty':{'name':"rajesh",'salary':232332},'counseler':{'name':"puja",'salary':232332}}


# india={'mahashtra':{'parbhani':['manvat','pathri'],'akola':['akot','gygu']}}
# print(india)
'''
how to access data from dict
syntax:
var[key]   return value
'''

# print(deparmet['placemt'][101]['salary'])
# print(deparmet['faculty']['salary'])

'''
h0w to add data 
var[key]=value
'''
# deparmet['faculty']['age']=31
# deparmet['counseler']['age']=56
# print(deparmet)

'''
how to update
var[key]= new value

'''

# deparmet['placemt'][101]['name']='arjun'
# print(deparmet)
'''
how to delete data from dictonary
pop.(key)
'''
# deparmet['placemt'][101].pop('name')
# deparmet['counseler'].pop('salary')
# print(deparmet)
# deparmet.keys()
# print(deparmet.keys())
# print(deparmet)
# print(deparmet.values())
# print(deparmet.items())
# print(placement_team.values

placement_team={101:{'name':"rajesh",'salary':2323,'marks':{"math":19,"phy":23}},102:{'name':'shanker','salary':67890}}
placement_team[101]['nickname']="op"
placement_team[101]['marks']['english']=789
print(placement_team)

print(placement_team[102]["name"])

