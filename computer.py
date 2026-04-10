class computer:

    def __init__(self):
        self.__priv = 900

    def display(self):
        print("The max price of computer is ",self.__priv)

    def setmaxprice(self,x):
        self.__priv = x


c1 = computer()
c1.display()
c1.__priv = 1200
c1.display()
c1.setmaxprice(1200)
c1.display()
        