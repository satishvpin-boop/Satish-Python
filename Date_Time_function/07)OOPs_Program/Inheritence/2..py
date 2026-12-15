class customer_cls():

    def __init__(self,c_id,c_name,c_pur_amt):
        self.id = c_id
        self.name = c_name
        self.pur_amt = c_pur_amt

    def customer_details(self):
        print(f"\nCustomer ID : {self.id}\nCustomer Name: {self.name}\nPurchase Amount : {self.pur_amt}")


class Discount_cls(customer_cls):

    def apply_discount(self):
        discount = self.pur_amt * 10/100
        final_amt = self.pur_amt - discount

        super().customer_details()
        #obj_discount.customer_details()
        print(f"\nDiscount: {discount}\nFinal Amount : {final_amt}")

#**************************  BLUE PRINT - CLASS ENDED ************************************************************


cid = input("\nEnter custoemr id:")
cname =input ("Enter customer name:")
purchase_amt = int(input("Enter customer total  purchase amount:"))

obj_discount = Discount_cls(cid,cname,purchase_amt)

obj_discount.apply_discount()



#super() is built-in function whih allows  you  to call  methods of superclass in a subclass.
#This is particularly useful  when you want to invoke methods from the parent class within child class.



