

#Accessing  Private Members Using  Public Methods

#We can createa public method inside a class that uses a private member.
#This public method can be called from outside class,
#allowing  us to access the private member indirectly  .

class cls_Emp :

    def __init__(self,eid,ename,sal):
        self.id = eid
        self.name = ename
        self.__salary =  sal

    def display_sal_details(self):

        bonus =  self.__salary * 10/100
        print("\n Emp id:",self.id,"\nEmployee Name:",self.name,"\nSalary:",self.__salary,"\nBonus:",bonus)

obj_Emp = cls_Emp(1005,'Rakesh',70000)
obj_Emp.display_sal_details()

#print("ID:",obj_Emp.id)
#print("Name:",obj_Emp.name)
#print("Salary:",obj_Emp.__salary)
