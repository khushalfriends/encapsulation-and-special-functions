class myclass:
    __privateVar = 35


    def __privMeth(self):
        print("Hi, i am in the class")

    def hello(self):
        print("The value of private variable is: ", myclass.__privateVar)


ob1 = myclass()
ob1.__privMeth()
ob1.hello()
