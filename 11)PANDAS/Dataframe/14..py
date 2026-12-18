#Filling  missing  values with a specified value only for  a particular column .

#Replace Null  values in the "State" column  with the state name as  "KARNATAKA"

import pandas as pd

df_sales = pd.read_csv ("C:/Users/hp/Downloads/SalesJan2025.csv")

df_sales["State"] = df_sales["State"].fillna("KARNATAKA")

df_sales["Country"] = df_sales["Country"].fillna("INDIA")

df_sales.to_csv("D:/NSR_PYTHON_PROGRAM/output_files/SalesJan2025_report1.csv")

print("A new file has been generated with  Updated Data Successfully!")

