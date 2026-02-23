try:
    with open("stud1.data") as fp:
        print("file opende in read mode")
        print("type of fp=",type(fp))
        
except FileNotFoundError:
    print("file does exist")
    




# wap which will obtained internal information 
# about
# files suvh as file name ,file mode,readibilty,
# wridability,and closabilty 