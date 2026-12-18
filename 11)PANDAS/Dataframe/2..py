import pandas as pd

nsr_courses = { "course":["Pyhton","Hadoop","DWH","Automation","SQL"],
                "No of students":[15,7,10,20,5,9]
            }

df_nsr = pd.DataFrame(nsr_courses)

print(df_nsr.to_string(index=False))

#In dictionary  both lists arrays/items must be samelength,else will  throw error

#my data set  = { "course":["Pyhton","Hadoop","DWH","Automation"],
              #  "No of students":[15,7,10,20,5,9]}

#ValueError : All arrays must  be  of same  length  
            
