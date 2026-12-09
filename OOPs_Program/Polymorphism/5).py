#in one class how many init function can be used  and when we havemultiple init function what will happen
#last method will  execute , so  no point of having  more init methods 

class NSR_main_class () :

    def  __init__(self):

       print("I am belonging to NSR_main_class __init__ function")

    def __init__(self):

       print("Testing second init functions")

    def __init__ (self):

        print("Testing overloading concepts")

    def __init__(self):

        print("Testing Double overloading concepts")


obj  =  NSR_main_class()
