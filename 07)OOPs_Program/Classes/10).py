class nsr_student() :

    institute_name = "\nNSR Technologies" #class/Global  level  variable


    def __init__(self,name,degree):

        self.name = name #Instance level variables
        self.degree = degree #Instance level  variables

    def fee_details(self):
        Tot_fee = 36000 #Method level  variable (Local)
        Discount = 2000 #Method  level  variable (Local)
        Final_fee = Tot_fee - Discount

        print(self.institute_name)
        print("\nstudent name:",self.name)
        print("Degree:",self.degree)

        print("\nTotal Fee:",Tot_fee)
        print("Discount",Discount)
        print("Finale fee to be paid:",Final_fee)

obj1 = nsr_student ("ASHOK", "MCA")
obj1.fee_details()


