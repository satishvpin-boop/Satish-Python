#init func with  input func


class Cls_Car() :

    def __init__(self):

        self.model = input("Enter Model name:")
        self.yaer = input ("Enter  Year:")

    def Display_car_details(self):

        print("Car model:",self.model,"year:",self.year)

obj_car = Cls_Car()
obj_car.display_car_details()


    
