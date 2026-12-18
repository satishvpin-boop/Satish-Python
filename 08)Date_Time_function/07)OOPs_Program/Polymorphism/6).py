
class NSR_main_class():  #parent class 

    def __init__(self):

        print("I am belonging to  NSR_main_class __init__ function")


class NSR_sub_class(NSR_main_class):  # inheritence  #child class

    def __init__(self):

        #super().__init__()  # also uncomment and execute to see different output 

        print("I am belonging to NSR_sub_class __init__  function")

#obj_nsr1 = NSR_main_class()
obj_nsr2 = NSR_sub_class()
