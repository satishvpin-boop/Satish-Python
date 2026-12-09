
a= "D:/Nsr_Program/nsr1.txt"

f1 = open(a,'w')

f1.write("welcome to NSR\n")
f1.write('5001,keyboard,5000\n')
f1.write('5002,watch,2500\n')
f1.close()

print("\nThe below data has been successfully over written in file.\n")

f2 = open("D:/Nsr_Program/nsr1.txt","r")
print(f2.read())
f2.close()
