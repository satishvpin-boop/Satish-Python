#Business requirement : ADTDC courier service company wants to findout the shipping cost  based on the
#destination of the package and its weight .

destination = input("\nEnter the destination:")

#Rs.100  flat  rate for domestic shipping
domestic_rate = 100

#Rs.30  additional  amount  per kg  for international  shipping plus domestic_rate
international_rate_per_kg = 30

if destination == 'Hyderabad' :
    shipping_cost = domestic_rate
    print("The shipping cost to",destination,"is Rs.",shipping_cost)

elif destination == 'Chennai' :
    shipping_cost = domestic_rate
    print ("The shipping  cost to", destination, "is Rs.",shipping_cost)

else :
    weight = float(input("Enter the weight of the package in kg : "))
    shipping_cost = domestic_rate + (weight * international_rate_per_kg)

    print("The shipping cost to", destination, "is Rs.",shipping_cost)


    
