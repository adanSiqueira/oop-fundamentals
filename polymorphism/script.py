# Polymorphism

class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def start(self):
        print(f"Vehicle is starting.")

    def stop(self):
        print(f"Vehicle is stopping.")

class Car(Vehicle):
    def __init__(self, brand, model, year, num_doors):
        super().__init__(brand, model, year)
        self.num_doors = num_doors

    # Changing the behavior of the start method: that's polymorphism
    def start(self):
        print(f"{self.brand} {self.model} car is starting with a roar!")
    
class Motorcycle(Vehicle):
    def __init__(self, brand, model, year):
        super().__init__(brand, model, year)


# List of vehicles to inspect
vehicles: list[Vehicle] = [
    Car("Toyota", "Camry", 2020, 4),
    Motorcycle("Yamaha", "YZF-R3", 2021)
]

for vehicle in vehicles:
    print(f'Inspecting {vehicle.brand} {vehicle.model} ({type(vehicle).__name__})')
    vehicle.start()
    vehicle.stop()



