# Discount on purchase order amount

purchase_amt = float(input("\nEnter your purchase amount:"))

qual_disc_amt = 1000

if purchase_amt >= qual_disc_amt :

    discount = purchase_amt * 0.1
    Final_amount = purchase_amt - discount

    print("\nCongratulations! you have got 10% discount on your purchase")
    print("Your purchase amount is :", purchase_amt)
    print("Discount amount is :",discount)
    print("Final Amount is :",Final_amount)

else :
    print("\nSorry you  are not eligible for discount")
    print("your final order amount is :", purchase_amt)

    
