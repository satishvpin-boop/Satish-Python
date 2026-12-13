
def products() :

    try :

        product_id = input("\nEnter the product ID:")
        quantity = int(input("Enter the quantity:"))
        price = float(input("Enter the price per unit:"))

        total_amount =  quantity * price
        print(f"\nTotal Order Amount for product ID (product_id) : {total_amount:.2f}")

    except ValueError :
        print(f"\nMessage:Quantity and  price must be a numeric value.")


products()
