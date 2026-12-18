class cls_car():

    def __init__(self,model,year,price):
        self.m = model
        self.y = year
        self.p = price

obj_car = cls_car("maruti",2015,600000)
print(f"\nCar name:{obj_car.m},Model:{obj_car.y},price:{obj_car.p}")

obj_car = cls_car("skoda",2024,1200000)
print(f"\nCar name:{obj_car.m},Model:{obj_car.y},price:{obj_car.p}")

