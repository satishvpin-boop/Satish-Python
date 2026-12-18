# unique avoiding duplicate loading 



import pandas as pd

df1 = pd.read_excel("C:/Users/hp/Downloads/Cust_file1.xlsx")
df2 = pd.read_excel("C:/Users/hp/Downloads/Cust_file2.xlsx")

#combine the data from both  files 
df_combined = pd.concat([df1,df2])

#Find duplicates across both files (complete row match)
dup_rows = df_combined.duplicated()
duplicates_all = df_combined[dup_rows]
duplicates_all.to_excel("D:/NSR_PYTHON_PROGRAM/output_files/report9.xlsx",index=False)

#drop_duplicates() keeps only one copy row.
#duplicates_unique = duplicates_all.drop_duplicates()
#duplicates_unique.to_excel("D:/NSR_PYTHON_PROGRAM/output_files/duplicate_unq_rows.xlsx",index=False)
print("Duplicate rows written successfully")




