class account:
    def getaccountdetaeils(self):
        self.acno=1234
        self.__cname="naresh"
        self.bal=3.4
        self.pin=8989
        self.bname="sbi"
        
       
ac=account()
ac.getaccountdetaeils()

# print("account no{}".format(ac.acno)) 
print("account holder name:  {}".format(ac.cname))  