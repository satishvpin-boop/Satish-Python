#here nsr_list  converted into  a pandas Series 'nsr'  


import  pandas

nsr_list = [5,8,10]

nsr = pandas.Series(nsr_list)   # S should be capital in series , it is built in class name 

#print(nsr)

#remove index
print(nsr.to_string(index = False))    

#pandas is  a library
#series is a class of pandas library
#nsr is a object  of pandas.series class 
