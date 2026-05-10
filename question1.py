class Vehicle:
    def start(self):
        print("start")

class Car(Vehicle):
    def drive(self):
        print("drive")
car = Car()

car.start()
car.drive()

