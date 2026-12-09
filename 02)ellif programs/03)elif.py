print("\n=== MHR Technologies  Pvt Limited ===")
print("Software Testing  service cost  Estimator")

service = input("\nEnter testing service (ETL/AI/Automation) : ").lower()

if service == "etl" :
    print("ETL Testing Cost : Rs.15,000")

elif service == "automation" :
    print("Automation Testing Cost  :  Rs.30,000")

elif service ==  "ai" :
    print("AI Testing  cost : Rs.25000")

else :
    print("Invalid service selected. Please choose a valid teting service")
    
