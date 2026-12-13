#Handling  FileNotFoundError

import pandas as pd

try  :

    df_customer = pd.read_csv("C:/Users/hp/Downloads/customer1.csv")   # customer1.csv does not exist  
    print(df_customer.to_string(index=False))

except FileNotFoundError :
    print("Message : The File does not exist")
