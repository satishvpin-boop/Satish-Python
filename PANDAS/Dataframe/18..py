#program to  summarised total_qty_sold and total_sales on country and productwise .

import pandas as pd

df_sales = pd.read_csv("C:/Users/hp/Downloads/SalesJan2020.csv")
country_prod_sale = df_sales.groupby(["Country","Product"]).agg(Product_Sold_Qty =("Product","count"),Total_sale = ("Price","sum")).reset_index()
country_prod_sale.to_excel("D:/NSR_PYTHON_PROGRAM/output_files/output_report3.xlsx",index =False)
print("Country and  product wise summarised output file generated successfully")

#The agg() method is used to apply  aggregate functions to one or more columns .

#agg(Total_sale = ("Price","sum")
