import pandas as pd

df_emp = pd.read_excel("C:/Users/hp/Downloads/Employee_Sample_Data.xlsx")
print(df_emp.to_string(index=False))

#will display  top  5 and bottom 5 rows.
#print(df_emp)
#we get error ,so we need to install library  in command prompt using pip install openpyxl
