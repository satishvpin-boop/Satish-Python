
file1 =  open("D:/Nsr_Program/nsr1.txt"  , "w")

file1.write("\nWelcome to sss technologies")
file1.write("\nWe are providing outsource service to IT companies")
file1.write("\nWe provide candidates  for ETL Testing  ,Automation Testing")
file1.close()

print("\nData successfully written in nsr1.txt file")


file2 = open("D:/Nsr_Program/nsr1.txt" , "r")
print(file2.read())
file2.close()
