class Vehicle:
    def __init__(self, brand, model):
        self.brand = "brand"
        self.model = "model"

    def display_vehicle(self):
        print("Brand Name:", self.brand)
        print("Model Name:", self.model)

class Car(Vehicle):
    def __init__(self, brand, model, fuel_type, seats):
        super().__init__(brand, model)
        self.fuel_type = ""
        self.seats = ""

    def display_car(self):
        self.display_vehicle()
        print("Fuel Type:", self.fuel_type)
        print("Number of Seats:", self.seats)

class Bike(Vehicle):
    def __init__(self, brand, model, engine_capacity, mileage):
        super().__init__(brand, model)
        self.engine_capacity = engine_capacity
        self.mileage = mileage

    def display_bike(self):
        self.display_vehicle()
        print("Engine Capacity:", self.engine_capacity)
        print("Mileage:", self.mileage)
car1 = Car("BMW", "BMW M340i xDrive", "Petrol", 7)

bike1 = Bike("Yamaha", "R15", "155cc", "45 km/l")
print("----- CAR DETAILS -----")
car1.display_car()
print("\n----- BIKE DETAILS -----")
bike1.display_bike()
