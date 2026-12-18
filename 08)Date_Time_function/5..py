from  datetime import datetime

#Displaying date & time
dt = datetime.now()    #dt  is object of class
print(dt)

#Displaying date in day/month/year(14/05/25) format.
dt1 = dt.strftime("%d/%m/%y")  # strftime is a function
print("Date:",dt1)

#Displaying date in "14-may-2025"format.
dt2 = dt.strftime("%d-%h-%y")
print("Date:",dt2)

#Displaying Time hours :minute:seconds format.
dt3 = dt.strftime("%H:%M:%S")
print("Current Time is :",dt3)

#Displaying Date and Time both .
dt4 = dt.strftime("%d-%m-%y %H:%M:%S")
print("Date :",dt4)




