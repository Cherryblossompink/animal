# Parent class
class Animal:
    def __init__(self, name):
        self.name = name
    def make_sound(self):
        print("Some animal's sound")
# Child classes
class Dog(Animal):
    def make_sound(self):
        print(f"{self.name} says WoOoOoF!🤪🐶")
class Cat(Animal):
    def make_sound(self):
        print(f"{self.name} says MeOoOoOoOw!🤪🐱")
class Cow(Animal):
    def make_sound(self):
        print(f"{self.name} says MoOoOoOoOo!🤪🐮")
# Create Animals
dog = Dog("Caramel")
cat = Cat("Oreo")
cow = Cow("Buttercup")
# Test sounds
dog.make_sound()
cat.make_sound()
cow.make_sound()                           