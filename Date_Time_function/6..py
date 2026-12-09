from  datetime import datetime

#Displaying date & time
dt = datetime.now()

date_format = dt.strftime("%d/%m/%y")

time_format = dt.strftime("%I:%M:%S %p")

print("\nCurrent Date & Time is :",date_format,time_format)

#output:Current Date & Timeis :14/05/25 09:04:58 AM

#Note:
#%I:Hour(12-hour clock) (Note: 'I'should be in capital letter)
#%M: Minute
#%S: second
#%p : AM or PM. (Note: 'p' should be in small letter)

