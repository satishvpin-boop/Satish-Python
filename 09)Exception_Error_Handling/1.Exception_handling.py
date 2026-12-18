def products ():

    try:
        product_id = input("Please Enter the Product ID: ")
        quantity = int(input("Please Enter the Quantity: "))
        price = float(input("Enter the price per unit: "))

        total_amount = quantity * price
        print(f"\nTotal Order Amount for product id {product_id}: {total_amount:.2f}")

    except ValueError:
        print(f"\nMessage:Quantity and price must be a numeric value.")

products()
