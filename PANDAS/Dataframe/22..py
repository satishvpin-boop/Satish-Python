#Program  to export only  specific selectivecolumns from sourcefile to target  file

import pandas as pd

df_sales = pd.read_csv("C:/Users/hp/Downloads/SalesJan2020.csv")

single_col_filter = df_sales["Country"] # single column selecting
single_col_filter.to_csv(f"D:/NSR_PYTHON_PROGRAM/output_files_single_column.csv",index =False)

multi_col_filter = df_sales [["Product","Price","Payment_Type","Country"]]
multi_col_filter.to_csv(f"D:/NSR_PYTHON_PROGRAM/output_files_multi_column.csv",index =False)

print("Selective columns data exported into  a  new file")


#-------
#Why  two brackets:df[["Product","Price","Payment_Type","Country"]]
#Single Bracket [ ] --- selects a single column 
