class vehicle:
    def __init__(self,max_speed,mileage):
        self.maxspeed=max_speed
        self.mileage=mileage
obj=vehicle(240,18)
print("The maximum speed of the vehicle is:",obj.maxspeed)
print("The mileage of the vehicle is:",obj.mileage)