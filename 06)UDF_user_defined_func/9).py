"""
Requirements :  Shopping  Cart Billing System
Develop a  python program  to calculate the total  billing amount for
products purchased by a customer and apply discounts  based on the total order value.
"""

#checking  eligibility  of discount for this order_amt

def get_discount(ord_amt):
    if ord_amt >1000 and ord_amt <=2000:
        return ord_amt * 0.05
    elif ord_amt > 2000 :
        return ord_amt * 0.10
    else:
        return ord_amt * 0.0

#****************Function Ended ****************************************************

products = {
    "T-shirt" : 1000,
    "Chair" : 2000,
    "Watch" :5000
    }

quantities = {}

for item in products :
    quantities[item] = int(input(f"\nEnter Quantity of {item}: "))

#Calculate total orderamount of all  items
    total_amount = 0

for prod,qty in quantities.items():

    prod_price = products[prod]
    amount = qty * prod_price
    total_amount = total_amount + amount
    #total_amount += amount


#calling  the function by passing parameter value as total_amount
discount = get_discount(total_amount)
final_price = total_amount - discount

# Display results
print(f"\nTotal price : Rs.{total_amount :.2f}")
print(f"Discount: Rs.{discount:.2f}")
print(f"Final price after discount: Rs.{final_price:.2f}")
