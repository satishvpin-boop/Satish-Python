import pandas as pd

df_cust = pd.read_csv("C:/Users/hp/Downloads/customer.csv")
print(df_cust.head())  # head

#print(df_cust.head().to_string(index =False))
#print(df_cust.head(3).to_string(index =False))


#If you  do not specify  the number of rows for the head() method,
#it will return 5 rows by default 
