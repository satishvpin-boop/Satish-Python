#fillna will replace null value with  specified value
#fILLING MISSING  VALUES WITH  A SPECIFIED VALUE "NSR" and export the output into  another file

#fillna(): is apandas DataFrame method that replaces missing  vaues with the specified value .

import pandas as pd

df_sales = pd.read_csv("C:/Users/hp/Downloads/SalesJan2025.csv")

df_sales = df_sales.fillna("NSR")
df_sales.to_csv("D:/NSR_PYTHON_PROGRAM/output_filesSalesJan2025_report.csv")

#df_cleaned_data =  df_sales.fillna("NSR")
#df_cleaned_data.to_csv(
print("A new file has been generated with Updated Data Successfully!")
