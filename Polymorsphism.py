class cat:
    def speak(self):
        print("meow")

class dog:
    def speak(self):
        print("woof")
animals=[cat(),dog()]
for animal in animals:
    animal.speak()  #Different behaviour based on object type.

