#Extracting  Day,Month , and  year from the Date Class.

from datetime import date

dt = date.today()
print(dt)

print(dt.day,dt.month,dt.year)

print(dt.month,dt.day,dt.year)

print("Current Day:", dt.day)
print("Current Month:",dt.month)
print("Current Year:",dt.year)


#Here
#datetime : is a module
#date : is a class
#today(): is a method/function
#day,month,year: are the attributes of today() function (integer data type)
