#Summarizing  employees department wise  total salaries and loading
#the summarized data into a new excel file.
#Assigning  Alias names  for multiple columns.

import pandas as pd
from datetime import datetime

dt = datetime.now()
dt1 = dt.strftime("%d-%m-%y")

df_emp =pd.read_excel("C:/Users/hp/Downloads/Employee_Sample_Data.xlsx")
emp_dept_total_sal = df_emp.groupby("Department")["Annual Salary"].sum().reset_index()

#Assigning Alias names for multiple columns
emp_dept_total_sal = emp_dept_total_sal.rename(columns={"Department":"Departmentwise","Annual Salary":"Total_Salary"})
emp_dept_total_sal.to_excel(f"D:/NSR_PYTHON_PROGRAM/output_files/output_report4_{dt1}.xlsx", index =False )  #dt1 = date ,we dont want file to overwrite so adding date        

print("Employees Department wise summarized data file generated successfully!")
