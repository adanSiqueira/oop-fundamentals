# Inheritance

class Vehicle():
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def start(self):
        print(f"{self.brand} {self.model} is starting.")
    
    def stop(self):
        print(f"{self.brand} {self.model} is stopping.")
    
class Car(Vehicle):
    def __init__(self, brand, model, year, num_doors):
        super().__init__(brand, model, year)
        self.num_doors = num_doors
    
    def open_trunk(self):
        print(f"Opening the trunk of the {self.brand} {self.model}.")

class Bike(Vehicle):
    def __init__(self, brand, model, year, bike_type):
        super().__init__(brand, model, year)
        self.bike_type = bike_type
    
    def do_wheelie(self):
        print(f"The {self.brand} {self.model} is doing a wheelie!")
