''' 
class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species

class Dog(Animal):
    def __init__(self, name, species, breed):
        super().__init__(name, species)
        self.breed = breed

    def bark(self):
        return f"{self.name} is barking!"

# Object instantiation
dog = Dog("Buddy", "Mammal", "Golden Retriever")
print(dog.name, dog.species, dog.breed)
print(dog.bark())

'''

class Vehicle:
    def __intit__(self, brand, speed):
        self.brand = brand
        self.speed = speed
        
class Car(Vehicle):
    def __init__(self, brand, speed, fule_type):
        super().__init__(brand, speed)
        self.fuletype = fule_type
        

        
    def display_details(self):
        return f"Brand: {self.brand}, Speed: {self.speed} km/h, Fuel Type: {self.fuel_type} "
    
my_car = Car("ttd", 280, "col")

print(my_car.brand)
print(my_car.speed)
print(my_car.fuleType)
print(my_car.display_details())