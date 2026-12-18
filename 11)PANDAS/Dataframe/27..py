


import pandas as pd

df_cust = pd.read_csv("C:/Users/hp/Downloads/customer_decode.csv")
df_decode = pd.read_csv(

#create Decode Dictionary 
decode_data = dict(zip(df_decode["code"],df_decode["Description"]))

#Decode matching  values
#df_cust["city"] = df_cust["city"].map(decode_data)

#Decode matching values,retain unmatched values as it is .
#df_cust["city"] = df_cust["city"].map(decode_data).fillna(df_cust["city"])

#Decode matching values , retain unmatched values as it is , and replace NULL values with  'NULL'.
df_cust["city"] = df_cust["city"].map(decode_data).fillna(df_cust["city"]).fillna("NULL")
df_cust.to_csv("D:/NSR_PYTHON_PROGRAM/output_files_decode.csv",index = False)
print("A new file generated with  Decoded Data Successfully!")

'''
what is dict?
dict is a built-in python function used to create a Dictionary.
Adictionary  stores data in Key  : value pairs

what  does zip() do ?
zip(df_decode["code"],df_decode["Description"])
It combines the two columns  like this :

zip :
("BNG", "BANGALORE")
("DEL" , "DELHI")
("HYD" ,"HYDERABAD")
("CHN","CHENNAI")

dict():
("BNG" :"BANGALORE")
("DEL" :"DELHI")
("HYD" :"HYDERABAD")
("CHN" :"CHENNAI")


nOTE :
zip() combines corresponding  values from two columns
dict() converts those pairs into a dictionary
'''
