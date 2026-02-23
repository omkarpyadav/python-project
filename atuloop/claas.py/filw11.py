# wap which will domanstrate how to wride data to the file
# 
with open("addr1.data","w") as fp:
    fp.write(str(100))
    fp.write("kvr")
    fp.write(str(11.11))
    print("data written in file ")