import numpy  

#create list
nsr_list = [10,20,30,40]
print(nsr_list)


#create numpy  array using nsr_lsit and passing the list to array as argument
nsr_array = numpy.array(nsr_list)
print(nsr_array)

'''
#Array is a function in the numpy module (not a class)

Note1 : Arrays can only store data of  a similar type .
Note2 : Python Listcan store different types of data.
Note3 : All items in a Numpy  array must be of same datatype.
so if you mix strings and numbers,Numpy will convert everything to strings
Note4 : Numpy  arrays are used to work for numbers and calculations .'''
