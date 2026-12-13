#Selecting  specific single row  by using  iloc() method  iloc ---index location

import  pandas  as pd

data = {"Course": ["DWH" ,"Hadoop","SQL","Python"],
        "Fees": [20000,25000,10000,30000]}

df_data = pd.DataFrame(data)
#print(df_data)
#print(df_data.to_string(index=FALSE))

#Selecting single row
#print(df_data.iloc[1])

#selecting  multiplerows
print(df_data.iloc[[0,2]].to_string(index=False))

#In Pandas,iloc is used for integer-based indexing.
#single bracket [] - selects a single row.
#example : print(df_data.iloc[1])
