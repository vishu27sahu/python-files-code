

#Method overloading
class Cat:
    def speak(self):
        print("Meow")

class Dog:
    def speak(self):
        print("Woof")
animals=Cat()
animals.speak()
animals=Dog()
animals.speak()
animals=[Cat(),Dog()]
for animal in animals:
    animal.speak() 

#Method overriding will works in inheritance  concept only
class Cat:
    def speak(self):
        print("Meow")

class Dog(Cat):
    def speaks(self):
        print("Woof")
animals=Dog()
#animals.speak()
animals.speaks()


