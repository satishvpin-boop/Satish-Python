import  numpy as np
import pandas as pd

df_sale = pd.read_csv ("C:/Users/hp/Downloads/Monthly_Sales (1).csv")

month = df_sale['Month'].values  # values ---attribute
sale = df_sale['Sales'].values

tot_sale = np.sum(sale) #sum is funch of numpy
avg_sale = round(np.mean(sale)) #mean()  -- is equal to avg() function
high_sale = np.max(sale)
low_sale = np.min(sale)


print("\nTotal Sales:",tot_sale)
print("\nAverage Sales:",avg_sale)
print("\nHighest Sale:",high_sale)
print("\nMinimum Sale:",low_sale)


above_avg_sale  = sale[sale > avg_sale]  #if condn is false - dont take value ,if condn is true - takethat value  
#above_avg_sale = [sale > avg_sale]  if condn is false = false , if condn is true = true
print("\nSales above average monthly  sales :" , above_avg_sale)

below_avg_sale  = sale[sale < avg_sale]  #if condn is false - dont take value ,if condn is true - takethat value  
#above_avg_sale = [sale > avg_sale]  if condn is false = false , if condn is true = true
print("\nSales below average monthly  sales :" , below_avg_sale)


'''
here using brackets [] to filter the sale array.
sale > avg_sale creates a Boolean array - an array  of True or False
values.
sale[sale>avg_sale] means:Give onlythe values in sale where the condition is True.'''


