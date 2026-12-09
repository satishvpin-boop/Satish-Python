class nsr_calculator():

    def addition(self,a,b):
        x= a+b
        print(x)

    def addition(self,a,b,c):
        x= a+b+c
        print(x)

    def addition(self,a,b,c,d):
        x=a+b+c+d
        print(x)

nsr_obj = nsr_calculator()
nsr_obj.addition(10,20,30,40)
#nsr_obj.addition(10,20) this will give error


"""
Note : python does not support method overloading.

In the traditional  languages like java or  C++
in those languages ,  we can definemultiple methods
within the same name but different parameters andthe compiler determines
which method to call  based on arguments passed

Note :  In python ,  if you define a  method with the same name more than once in a class,
the last one will  overwrite the previous ones

Note : The above program always considering the last method which is expecting 4 parameters

Error : Type Error : nsr-calculator.addition()missing 1  required positional  argument : 'c'  """
