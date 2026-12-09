#This program belongs to insurance domain

print("\nAge Group : young , senior")
print("Health Condition : fit, unfit")

age = input("\nEnter Age Group: ").lower()
health = input("Enter Health Condition: ").lower()

if  age == "young" and  health =="fit" :
    print("\nEligible for premium insurance plan" )


elif age =="senior" and  health == "fit" :
    print("\nEligible for senior citizen insurance")

elif age == "young" and health =="unfit" :
    print("\nEligible for Basic Insurance Plan")

else :
    print ("\nInsurance approval requires medical review.")
