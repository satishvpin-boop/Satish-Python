
class cls_nsr() :   # Father 

    nsr = "\nWelcome  to NSR Technologies"  

    def stu_details(self):  # son A

        stu_id =1
        sname ="kumar"

        print(self.nsr)  # belongs to  class / father
        print("\nStudent id:",stu_id)
        print("student name:",sname)


    def course_details(self):   #son B
        course = "Python Automation Testing"
        duration = "3 Months"

        print(self.nsr) # belongs to  class / father
        print("\nCourse Name:",course)
        print("Course Duration:",duration)


obj_cls_nsr = cls_nsr()

obj_cls_nsr.stu_details()
obj_cls_nsr.course_details()

        
