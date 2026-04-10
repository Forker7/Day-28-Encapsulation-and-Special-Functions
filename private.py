class myclass:

    def __init__(self,x):
        self.__privvar = x;

    def __private(self):
        print("The private number is",self.__privvar)

    def pub(self):
        print("The private number is",self.__privvar)

obj1 = myclass(10)

obj1.pub()
obj1.__private()