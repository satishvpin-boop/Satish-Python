inventory = {}

while True :
    item_name = input("\nEnter the Item name or  Type Stop : ").title()
    if item_name == 'Stop' :
        break

    qty = input("Enter the quantity:")

    if not  qty.isdigit() :

        print("\nInvalid Quantity,please enter valid Qty!")
        continue

    quantity = int(qty)


#Adding data to inventory
    if item_name in inventory:
        inventory[item_name]= inventory[item_name]+quantity
    else :
        inventory[item_name]=quantity

#Displaying the inventory information once user enter 'stop'

print("\nInventory:")

for item, qt in inventory.items():
    print(f"Quantity of {item}:{qt}")
    #print("Quantity of",item,":",qt)


    
