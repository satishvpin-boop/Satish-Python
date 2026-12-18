#Tail method() returns the headers (columns)  and a specfied
#number of rows , starting from bottom

import pandas as pd

df_customer = pd.read_csv("C:/Users/hp/Downloads/customer.csv")
print(df_customer.tail())
#print(df_customer.tail().to_string(index=False))
#print(df_customer.tail(3).to_string(index=False))

#If  number of rows is not specified , the tail() method will return the bottom 5 rows.
