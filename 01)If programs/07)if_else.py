
tot_items  =  int(input("\nEnter how many items are in yourshopping cart : "))

#How many items to Buy for  the Promotion
promotion_items = 5
voucher_amount = 1500

if tot_items  >=  promotion_items :

        print("\ncongratulations !,you are qualified for the promotion.")
        print("As a special offer,you will receive a voucher valueof Rs.",voucher_amount)

else :

       print ("\nSorry , you  need atleast 5 items to qualify for the promotion .")
       print("Consider adding more items  to your shopping cart to receive special offers")
       
