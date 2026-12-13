#A DataFrame by  removing  rows which  contain null values .

import pandas as pd

df_sales = pd.read_csv ("C:/Users/hp/Downloads/SalesJan2025.csv")

df_cleaned_data = df_sales.dropna()
print(df_cleaned_data.to_string(index=False))

#df_sales = df_sales.dropna()
#print(df_sales.to_string(index=False))


#dropna removes rows having null values in any column and gives only  records which doesent have null values

