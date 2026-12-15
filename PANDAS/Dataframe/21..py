import pandas as  pd
from  datetime import datetime

dt = datetime.now()
dt1 = dt.strftime("%d-%m-%y")

df_sales = pd.read_csv("C:/Users/hp/Downloads/SalesJan2020.csv")

country_sale = df_sales.groupby("Country")["Price"].sum().rename("Totale_sale").reset_index()

Filter_countries1 = country_sale.query('Country == "Australia" or  Country == "India"')
Filter_countries1.to_excel(f"D:/NSR_PYTHON_PROGRAM/output_files_report7.xlsx",index = False)


Filter_countries2 = country_sale.query('Country == "Australia" and Total_sale > 6000')
Filter_countries2.to_excel(f"D:/NSR_PYTHON_PROGRAM/output_files_report8.xlsx",index = False)

print("Data Exported Successfully!")
