class Product_cls :

    GST = 0.18   # global vaiable or class variable remains same 

    def __init__(self,pname,price):

        self.name = pname   # instance variable keeps changing
        self.price = price   #instance vaiable

    def Product_price(self):

        final_price = self.price + (self.price*self.GST)
        return final_price


obj_prod1 = Product_cls("T-shir",2000) # like counter 01 in Dmart
obj_prod2 = Product_cls("Shoes",5000) # like counter 02 in Dmart
obj_prod3 = Product_cls("Mobile",70000) # like counter 03 in Dmart

print(f"\n{obj_prod1.name} Final price (Includes GST) : Rs.{obj_prod1.Product_price():.2f}")
print(f"\n{obj_prod2.name} Final price (Includes GST) : Rs.{obj_prod2.Product_price():.2f}")
print(f"\n{obj_prod3.name} Final price (Includes GST) : Rs.{obj_prod3.Product_price():.2f}")
      
