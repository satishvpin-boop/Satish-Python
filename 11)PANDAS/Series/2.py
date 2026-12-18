#creating  a pandas  series with  custom index labels

import  pandas as pd  # pd is allias name 

course_list = [36000,35000,20000]

nsr = pd.Series(course_list)
print(nsr)

#This line changes the default index numbers to the custom names .
nsr = pd.Series(course_list,index = ["Python Fee:","ETL Fee:","Cloud Fee"])
print(nsr)

#print(nsr.to_string(index=false))  --- if index not required 
