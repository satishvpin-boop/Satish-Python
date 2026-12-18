import pandas as pd
from datetime import datetime

dt = datetime.now()
dt1 = dt.strftime("%d-%m-%y")

df_sales = pd.read_csv("C:/Users/hp/Downloads/SalesJan2020.csv")
country_sale = df_sales.groupby("Country")["Price"].sum().rename("Total_sale").reset_index()

#Filter data where Total_Sale is greater than 20000
Filtered_data = country_sale.query('Total_sale > 20000')   # Total_sale > 20000 is a string expression
Filtered_data.to_excel(f"D:/NSR_PYTHON_PROGRAM/output_files/output_report5.{dt1}.xlsx", index =False )
print("Total Sale > 20000 countries data exported into  new file!")

#query() is a method of DataFrame class, that  filters rows using  a string  expression.
                       
