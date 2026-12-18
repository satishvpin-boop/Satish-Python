class nsr_student_cls() :

    nsr = "Welcome to NSR Technologies"  # class variable(Global)

    def __init__(self):
        self.name = "Rakesh" #instance variable (belongs to object)

    def stu_details(self):
        grade = "A" #method (local) variable

obj = nsr_student_cls()

print(nsr_student_cls.nsr) #Accessing class level  variable without object
print(obj.name) #accessible
print(obj.grade)
# error - grade is not an instance variable and its alocal  variable 
