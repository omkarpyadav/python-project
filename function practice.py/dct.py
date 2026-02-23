# # # # print("ehejj")

# # # detail={"roll":1,"name":"omkar","percentage": 89}
# # # # for k in detail.keys():
# # # #     print(k)
# # # ks=detail.keys()
# # # # print(ks)
# # # for k,v in detail.items():

# # # 
# # #     print(f'the key are   {k} and values are  {v}')

# # # dict in dict 

# # # d1={"sno":10,"sname":"op","intmarks":{"phy":78,"eng":89,"mar":78},
# # #     "endmarks":{"ss":89,"cs":78,"dc":87},"teacher":"thakur"}

# # # for i ,j in d1.items():
# # #     print(i,j)
    

# # # a=d1["intmarks"]["phy"]
# # # print(a)

# # # for i in d


# # grades = {
# #     "Alice": {"Math": 85, "Science": 90, "English": 78},
# #     "Bob": {"Math": 92, "Science": 88, "English": 95},
# #     "Charlie": {"Math": 70, "Science": 75, "English": 80}
# # }


# person = {
#     "name": "John",
#     "address": {
#         "city": "New York",
#         "zip": 10001
#     }
# }


# print(person["address"]["city"])

# person["address"]["zip"]=567898
# print(person)


# person["address"]["countary"]="usa"

# print(person)


# disk = {
#     "Documents": {"files": 120, "size": 15},
#     "Pictures": {"files": 350, "size": 40},
#     "Videos": {"files": 80, "size": 120}
# }

# print(disk["Pictures"]["size"])
# total_size=0
# for folder in disk.values():
#     total_size=total_size+folder["size"]
#     print(total_size)


# system = {
#     "C:": {
#         "Documents": 15,
#         "Pictures": 40,
#         "Videos": 120
#     },
#     "D:": {
#         "Games": 200,
#         "Movies": 150
#     }
# }
# drive_totals = {}

# for drive, folders in system.items():
#     drive_totals[drive]= sum(folders.values())
#     print(drive_totals)