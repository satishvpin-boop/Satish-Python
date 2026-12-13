#Accessing  an item  by using  its index number or label.

import pandas as pd

course_fee = [36000,35000,20000]
nsr = pd.Series(course_fee)
print(nsr[0])

nsr1 = pd.Series(course_fee , index= ["Python","ETL","Cloud"])
print(nsr1["Cloud"])

