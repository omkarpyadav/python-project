try:
    with open("student3.data") as fp:
        print("================================")
        print("file open in write mode")
        print("="*40)
        print("file name:",fp.name)
        print("file opening mode:",fp.mode)
        print("is this file redable:",fp.readable())
        print("is this file redable:",fp.writable())
        print("is this file closed:",fp.closed)
        
    print("---------is the file closed: ",fp.closed)
except FileNotFoundError:
    print("file does not exist")