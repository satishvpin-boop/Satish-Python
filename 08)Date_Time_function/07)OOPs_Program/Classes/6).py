class Car():

    nsr = "\nWelcome to  NSR Car show room"

    def __init__(self,model,year):
        self.m =model
        self.y=year

    def Display(self):
        print(self.nsr)
        print(f"My car name is : {self.m} Year of Model is : {self.y}")

obj1_Car = Car("BMW", 2022)
obj1_Car.Display()

obj2_Car  = Car("Hyundai  Verna ",2024)
obj2_Car.Display()

