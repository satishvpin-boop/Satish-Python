
#cash is hidden in house but others have access
class Employee():

    def __init__(self,eid,ename,sal):

        self.emp_id = eid #public data member
        self.emp_ename = ename #public data member
        self.__salary =  sal #private data member


obj_emp = Employee(1001,"Ram",50000)


print("Employee id:  ",obj_emp.emp_id)
print("Employee name :  ",obj_emp.__emp_name)
print("Employee Salary :",obj_emp.salary) # Accessing  private data member

#Note :  The output of the above code will throw an error , since we are
# trying to access a private variable (__salary) that  is hidden from  outside the class.
