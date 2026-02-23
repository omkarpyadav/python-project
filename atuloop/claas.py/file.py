# program demontsarting opening the file
try:
    kvr=open("stud.data")
except FileNotFoundError:
    print("file does not exsist")
else:
    print("\n type of kvr",type(kvr))
    print("file opened in read  mode successfully")