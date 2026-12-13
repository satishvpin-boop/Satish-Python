#By default will  display  top  5 and bottom  5 rows .


import pandas  as pd

df_sales = pd.read.csv("C:/Users/hp/Downloads/SalesJan2020.csv")

print(df_sales)

#to display full data
#print(df_sales.to_string(index=False))    #converting into  string and  removing index
