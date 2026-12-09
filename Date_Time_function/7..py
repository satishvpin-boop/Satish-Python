#Calculating Number of  Days Between Dates.
#Calculating Number of  Days and Time Between  Dates.

from datetime import datetime

dt1 = datetime(year=2026, month=3 , day=10)
dt2 = datetime(year=2026, month=2, day=10)

dt_diff = dt1 - dt2
print("Number of Days difefrence Between two  Dates:",dt_diff)

t1 = datetime(year=2026,month=3,day=10,hour=12,minute=15,second=40)
t2 = datetime(year=2026,month=2,day=10,hour=10,minute=5,second=30)

t3_diff = t1 - t2
print("Date and Time difference:",t3_diff)

print(type(dt_diff))
print(type(t3_diff))

#A "timedelta" Object shows the Difference Between Two Dates or Times.
#here timedelta objects are : dt_diff,t3_diff

