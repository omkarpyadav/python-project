try:
    with open("studen10.data","x") as fp:
        print("================================")
        print("file open in write mode")
        print("="*40)
        print("file name:",fp.name)
        print("file opening mode:",fp.mode)
        print("is this file redable:",fp.readable())
        print("is this file writable:",fp.writable())
        print("is this file closed:",fp.closed)
    print("is the file is cloesd:",fp.closed)
except FileExistsError:
    print("file already exist")
    