class Account:
    def getaccountdetails(self):
        self.acno = 1234
        self.__cname = "naresh"
        self.bal = 3.4
        self.pin = 8989
        self.bname = "sbi"

    def samecustomer(self):
        print("=" * 50)
        print("current account name:", self.__cname)


# object creation
ao = Account()

# initialize data
ao.getaccountdetails()

# call method
ao.samecustomer()

        