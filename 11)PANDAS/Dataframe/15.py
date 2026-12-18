#This program  will remove duplicate rows from the DataFrame and
#export the unique rows to another file.


import pandas  as pd

df_cust = pd.read_csv("C:/Users/hp/Downloads/customer.csv")

df_unq_cust = df_cust.drop_duplicates()
df_unq_cust.to_csv("D:/NSR_PYTHON_PROGRAM/output_files/customer_report.csv")
print("Duplicates removed and data exorted successfully !")
