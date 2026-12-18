#map() is a method  of Pandas Series.This function applies to every
#value in the series9column) and  returns a  new result  .

import pandas as pd

df_cust = pd.read_csv("C:/Users/hp/Downloads/customer_decode.csv")
decode_data = {"BNG":"BANGALORE","DEL" :"DELHI","HYD:":"HYDERABAD","CHN":"CHENNAI"}

#Decode matching  values


df_cust = df_cust["city"].map(decode_data)
df_cust.to_csv("D:/NSR_PYTHON_PROGRAM/output_files_decode.csv",index = False)
print("A new file generated with  Decoded Data Successfully!")

#case :1
#Decode matching values,retain unmatched values as it is.
#df_cust["city"] = df_cust["city"].map(decode_data).fillna(df_cust["city"])
#df_cust.to_csv("D:/NSR_PYTHON_PROGRAM/output_files_decode.csv",index = False)
#print("A new file generated with  Decoded Data Successfully!")

#case:2
#Decode matching values , retain unmatched values as it is , and replace NULL values with  'NULL'.
#df_cust["city"] = df_cust["city"].map(decode_data).fillna(df_cust["city"]).fillna("NULL")
#df_cust.to_csv("D:/NSR_PYTHON_PROGRAM/output_files_decode.csv",index = False)
#print("A new file generated with  Decoded Data Successfully!")

