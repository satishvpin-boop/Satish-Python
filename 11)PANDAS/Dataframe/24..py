'''
compare two  excel  files and find unique rows (avoid duplicates)
across both files and write those unique rows into  a new excel file.
'''

import pandas as pd

df_cust1 = pd.read_excel("C:/Users/hp/Downloads/Cust_file1.xlsx")
df_cust2 = pd.read_excel("C:/Users/hp/Downloads/Cust_file2.xlsx")

#combine both DataFrames
combined_df = pd.concat([df_cust1,df_cust2])
unique_df = combined_df.drop_duplicates()

unique_df.to_excel("D:/NSR_PYTHON_PROGRAM/output_files/report8.xlsx",index=False)

print("Unique rows written to cust_unq_data.xlsx file.")

#note: pd.concat() is used to combine or join two or more DataFrames.

