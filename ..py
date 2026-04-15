class vechile:
    def __init__(self,fare,capacity):
        self.fare = fare
        self.capacity = capacity

    def display(self):
        print("Fare per person:", self.fare)
        print("Capacity:", self.capacity)


class bus(vechile):

    def total(self):
        total = self.fare * self.capacity
        print("Total fare for bus is:", total)
        print("Total fare for bus is:", total)

bus = bus(100, 50)

bus.display()
bus.total()
