#Function for  Discountcalculation  based on category and order amount.

def discount_calculate(category,ord_amount):
    discount_percentage = 0
    discount_amount = 0

    if category == "Food" :
        discount_percentage = 0.10
    elif category == "Electronics":
        discount_percentage = 0.15
    elif category == "Clothing" :
        discount_percentage = 0.20

    discount_amount = ord_amount * discount_percentage
    after_discount_price = ord_amount - discount_amount
    return after_discount_price

#*******************Function Ended************************************

prod_category = input("\nEnter product category:").title()
amount = float(input("Enter the order amount:"))

#calling function
final_price = discount_calculate(prod_category,amount)

print(f"\nFinal order amount after applying the discount for  \
{prod_category} category is: Rs.{final_price:.2f}")



