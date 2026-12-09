class customer_cls():

    def __init__(self,c_id,c_name,c_pur_amt):
        self.id = c_id
        self.name = c_name
        self.pur_amt = c_pur_amt

    def Display_customer(self):
        print(f"\nCustomer ID : {self.id}\nCustomer Name: {self.name}\nPurchase Amount : {self.pur_amt}")


class cls_preferred_customer(customer_cls):


    def Gold_customer(self):
        discount = self.pur_amt * 15/100
        final_amt = self.pur_amt - discount
        super().Display_customer()
        print(f"\nDiscount:{discount}")
        print(f"Final Amount:{final_amt}")
        print("\nThankyou for shopping with us!")
        print("You  are a valued Gold customer and received a 15%  Discount on your purchase amount")

    def Silver_customer(self):
        discount = self.pur_amt * 10/100
        final_amt = self.pur_amt - discount
        super().Display_customer()
        print(f"\nDiscount:{discount}")
        print(f"Final Amount:{final_amt}")
        print("\nThankyou for shopping with us!")
        print("You  are a valued Silver customer and received a 10%  Discount on your purchase amount")

    def Regular_customer(self):
        discount = self.pur_amt * 5/100
        final_amt = self.pur_amt - discount
        super().Display_customer()
        print(f"\nDiscount:{discount}")
        print(f"Final Amount:{final_amt}")
        print("\nThankyou for shopping with us!")
        print("You  are a valued Regular customer and received a 5%  Discount on your purchase amount")


#***************************8 Above code - Blue Print ************************************************


cid = input("\nEnter customer id: ")
cname = input("Enter customer name :")
purchase_amount = int(input("Enter customer total  purchase amount:"))

obj_cls_preferred_customer = cls_preferred_customer(cid,cname,purchase_amount)

if purchase_amount >=10000:
    obj_cls_preferred_customer.Gold_customer()
                                                    
elif purchase_amount >=5000 and  purchase_amount <10000:
    obj_cls_preferred_customer.Silver_customer()

else :
    obj_cls_preferred_customer.Regular_customer()

    

