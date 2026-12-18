#country wise productwise
#Generating a summary  of sales by country and product ,and exporting it to an excel file .


import pandas as pd

df_sales = pd.read_csv("C:/Users/hp/Downloads/SalesJan2020.csv")

country_sale = df_sales.groupby(["Country","Product"])["Price"].sum().reset_index()
country_sale = country_sale.rename(columns={"Price":"Total_sale"})
country_sale.to_excel("D:/NSR_PYTHON_PROGRAM/output_files/output_report1.xlsx",index = False)
print("Country wise summarised outut file generated successfully!")

#Note: The reset_index() function to  reset the index to the default integer index beginning at "0"

#Reset the index of the resulting DataFrame so that the grouped column Country are preserved as
# regular column  else it will  consider as a  index.
