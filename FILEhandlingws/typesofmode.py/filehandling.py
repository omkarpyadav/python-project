path="g.txt"

fd=open(path,"r")
print("file opened successfully in read mode")
# data=fd.read()
# data=fd.read(3)
# data=fd.readlines()
# print(data[2])

# data=fd.readlines()
# print(data)
# data=fd.readline()
# print(data)
# --------------------------------------------------------------------------
# --------------------------------------------------------------------------
# ============================================================

fd=open(path,"a")
# data="hello world"
data=["hello omkar\n","opyadav\n"]
# fd.write(data)
fd.writelines(data)
print("data written successfully")

print(data)