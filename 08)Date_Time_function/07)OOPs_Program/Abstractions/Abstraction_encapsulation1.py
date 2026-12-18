class  NSR_Bankaccount () :

    def __init__(self,account_no,balance=0):
        self.__acno = account_no
        self.__bal = balance

    def __about_bank(self):
        print("Welcome to NSR Investment Bank")

    def __get_account_number(self): #private function
        return self.__acno

    def __get_balance(self):#private function
        return self.__bal

    def bank_details(self):
        return self.__about_bank()

    def get_Account_details(self): #public function to call private function
        print("AccountNumber:",self.__get_account_number())
        print("Balance:",self.__get_balance())


class nsr_class():
    def __nsr_savings(self):
        print("our savings accountinterest rates is 5%")

    def get_interest_rates(self):
        return self.__nsr_savings()

    
