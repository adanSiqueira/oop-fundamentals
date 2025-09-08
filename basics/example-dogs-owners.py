class Dog:
    def __init__(self, name, breed, owner):
        self.name = name
        self.breed = breed
        self.owner = owner

    def bark(self):
        return "Woof!"

    def get_info(self):
        return f"{self.name} is a {self.breed}."

class Owner:
    def __init__(self, name, address = None, contact_number = None):
        self.name = name
        self.address = address
        self.contact_number = contact_number
        self.dogs = []

    def add_dog(self, dog):
        self.dogs.append(dog)

    def list_dogs(self):
        return [dog.get_info() for dog in self.dogs]
    
# Example usage

owner1 = Owner("Alice", "123 Dog St", "555-1234")
dog1 = Dog("Buddy", 'Golden Retriever', owner1)

owner2 = Owner("Bob")
dog2 = Dog("Mike", 'Beagle', owner2)

print(dog1.owner.name)
print(dog2.owner.name)
