#In this  program  we are trying  to access private and public variables
# of  NSR_Bank  class from  outside of the class  (sub-class)

class nsr_bank():

    def __init__(self,account_no,balance=0):

        self.nsr = "NSR Investment Bank"
        self.__acno = account_no
        self.__bal = balance

    def __get_account_number(self):# private function
        return self.__acno

    def __get_balance(self): # private function
        return self.__bal

    def get_Account_details(self): #public method to call private method
        print(self.nsr)
        print("Account Number:",self.__get_account_number())
        print("Balance:",self.__get_balance())

obj_nsr_bank = nsr_bank("817548265124",20000)
obj_nsr_bank.__get_Account_details()

#Trying  to call  private  members  outside the class 
obj_nsr_bank.__get_account_number()

#obj_nsr.__get_balance()

