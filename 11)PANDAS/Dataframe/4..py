#selecting  Ranges of rows by using iloc() method


import pandas as pd

data = {"course": ["DWH" , "Hadoop", "SQL" , "Python"],
        "Fees" : [20000,25000,10000,30000]
        }

df_data = pd.DataFrame(data)

print(df_data.iloc[0:3])

# display DWH,Hadoop & SQL -- index 3 (Python) will not  display  
