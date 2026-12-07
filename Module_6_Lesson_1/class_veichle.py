class Vehicle:
    # create init speed
 def __init__(self, max_speed, mileage):
    self.max_speed = max_speed
    self.mileage = mileage
modelX = Vehicle(22300000, 1)
print("Model Max Speed:", modelX.max_speed)
print("Model Mileage:", modelX.mileage)