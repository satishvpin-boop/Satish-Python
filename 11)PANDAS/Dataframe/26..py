#Find duplicates based on one (id) column

import pandas as pd

df_cust = pd.read_excel("C:/Users/hp/Downloads/Customer_dupl_data.xlsx")

#dup_rows = df_cust.duplicated(subset=['id'],keep = False)   #if duplicate -true , if not duplicate - false
dup_rows = df_cust[df_cust.duplicated(subset=['id'],keep = 'first')]
##dup_rows = df_cust[df_cust.duplicated(subset=['id'],keep = 'last')]

dup_rows.to_excel("D:/NSR_PYTHON_PROGRAM/output_files_duplicate_report.xlsx",index =False)

print("Duplicates based on 'id' writtn to  file !")


"""
#dup_rows = df_cust[df_cust.duplicated(subset=['id'],keep=False]
#print(dup_rows)

what is  subset? subset  tells pandas which columns  to use when checking
for duplicates.If you  dont use subset - Pandas checks All columns
If you  use subset -  Pandas checks only the specified columns

keep = False : show al rows that are duplicates.
keep = 'first' : will  skip  first duplicate row and return remaining  rows .
keep ='last:will skip  last duplicate row and return remaining rows.
"""

