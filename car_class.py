#modelling polymorphism among different classes
class car:
    def __init__ (self, model, brand):
        self.module = model
        self.brand = brand

    def move(self):
        print("drive")

class boat:
    def __init__ (self, model, brand):
        self.module = model
        self.brand = brand
    
    def move(self):
        print("sail")

class aeroplane:
    def __init__ (self, model, brand):
        self.module = model
        self.brand = brand

    def move(self):
        print("fly")

 # create new object of each classes   
car1 = car("ford","malina")
boat1 = boat("yatch","cruise")
aeroplane1 = aeroplane("boeing","745")

# polymorphism: each class exhibit different move behaviour
for v in (car1,boat1,aeroplane1):
    v.move()
