class Animal:
    def __init__(self, name, habitat):
       self.name = name
       self.habitat = habitat

class Dog(Animal):
    def __init__(self, name, habitat, breed):
        Animal.__init__(self, name,habitat)
        self.breed = breed
    
d = Dog("Bruno", "Home", "Labrador")
print(d.name)
print(d.breed)