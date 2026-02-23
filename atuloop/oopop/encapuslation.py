# encapsukation in python 

class account:
    def __init__(self):
        self.acno=1234
        self.cname="naresh"
        self.bal=3.4
        self.pin=8989
        self.bname="sbi"
        
ac=account()
print("account no{}".format(ac.acno)) 
print("account holder name:  {}".format(ac.cname))  