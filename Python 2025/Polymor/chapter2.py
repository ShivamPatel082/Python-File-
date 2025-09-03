class Car:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
    def move(self):
            
            print("Drive!")
class Boat:
    def __init__(self, model,brand):
        self.brand= brand
        self.model=model
    def  move(self):
            print("Sail")
class FighterJet:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
    def move(self):
            print("Fly")

car1 =Car("BMW","M5")
b2 =Boat("LNG-Powered Ships","RoRo")
Jet =FighterJet("Lockheed Martin","F-35 Lightning 2" )

for x in (car1,b2,Jet):
    x.move()