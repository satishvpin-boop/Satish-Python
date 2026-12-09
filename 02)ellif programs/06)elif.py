#Business requirement : A DTDC Courier service company  wants to find out  the shipping cost
#based on  the destination  of the package  and its weight

Indian_cities = ['Hyderabad','Chennai','Bangalore','Delhi']
Asian_countries = ['Malaysia','Singapore','Dubai']
Europe_countries = ['England','Ireland','Italy','Paris']

print("\nOur services in India:",Indian_cities)
print("Our services in  Europe:",Europe_countries)
print("Our services in Asian countries :",Asian_countries)

Domestic_Dest_amt = 100 #Rs.100  flat rate for domestic shipping
Asian_Dest_rate_per_kg = 20 #Rs.20 additional amount perkg for Asian country
Europe_Dest_rate_per_kg = 30 # Rs.30 additional amount per kg for Europe country

destination = input("\nEnter the destination:").title()


if  destination in Indian_cities :
     shipping_cost = Domestic_Dest_amt
     print("The shipping  cost  to",destination,"is: Rs.", shipping_cost)


elif destination in  Asian_countries :
    weight = float(input("Enter the weight of the package in kg:"))
    shipping_cost = Domestic_Dest_amt + (weight * Asian_Dest_rate_per_kg)
    print("The shipping  cost  to",destination,"is: Rs.", shipping_cost)


elif destination in  Europe_countries :
    weight = float(input("Enter the weight of the package in kg:"))
    shipping_cost = Domestic_Dest_amt + (weight * Europe_Dest_rate_per_kg)
    print("The shipping  cost  to",destination,"is: Rs.", shipping_cost)


else :

    print("Sorry we don't have service for",destination,"Destination")
    
