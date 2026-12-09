

Books = {
    "Etl Testing" : 300 ,
    "Hadoop Testing" : 500 ,
    "Manual Testing" : 200 ,
    "Python Testing" : 600,
    "Automation Testing" : 350,
    "Cloud Testing" : 700
    }

discount_percentage = 10
total_cost = 0
shopping_cart = []

#display books

print("\n***Welcome to NSR online book store ***")
print("\n===========Available Books  =============\n")

for book,price in Books.items():
      print(f"{book} Book price:Rs.{price}")

while True :

    selected_book =  input ("\nEnter book name to purchase (or type 'Done' to  checkout:  " ).title()

    if selected_book  == 'Done' :
        break

    if selected_book  in Books :
        total_cost =  total_cost + Books[selected_book]
        shopping_cart.append(selected_book)
        print(f"{selected_book}book  added to  cart.")

    else:
        print(f"sorry  the book {selected_book} is not available in the store.")

#Bill Generation

print("\n==========Final  Bill ============")

if len(shopping_cart)>2:
    discount = total_cost *  discount_precentage/100
    Final_cost = total_cost - discount
    print(f"\nYour total order amount is : Rs.{total_cost}")
    print(f"Discount applied : Rs.{discount}")
    print(f"Total cost after discount : Rs.{Final_cost}")
else:
    print(f"\nTotal cost of the order : Rs.{total_cost}")

print("\nThank you for shopping with us !")
print("visit again...\n")


