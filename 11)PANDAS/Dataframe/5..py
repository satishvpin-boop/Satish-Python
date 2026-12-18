#Reading .csv file from Pandas .
#By default will  display  top  5 and bottom 5 rows .

import pandas as pd

df_sales = pd.read_csv("C:/Users/hp/Downloads/SalesJan2025.csv")#read.csv is inbuilt function part of pandas library
print(df_sales)

#print(df_sales.to_string(index=False))
#read.csv function  is used to read CSV(comma separated values) files
# and return a dataframe.
