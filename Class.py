class car:
#class attribute (shared by all cars)
    wheels=4

#contructor(used to create objects)
def __init__(self,brand,model): 
  self.brand=brand
  self.model=model

#Method(action)

def display_info(self):
    print(f"{self.brand}{self.model}has {self.wheels}wheels")