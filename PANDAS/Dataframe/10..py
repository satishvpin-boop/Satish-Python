import pandas as pd

df_companies = pd.read_json("C:/Users/hp/Downloads/Companies_DATA1.json")

#print(df_companies)
print(df_companies.to_string(index=False))
