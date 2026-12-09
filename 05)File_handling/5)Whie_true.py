file_name = "D:/Nsr_Program/Student.txt"

#f1 = open(file_name,'a')

with open(file_name,'a') as f1:

    while True  :
        data = input("\nEnter student details (or) exit : " )

        #This statement will break the code when the user enter 'exit'

        if data.lower() == 'exit':
            break

        #This statement will  break the code when the user deosn't enter any data 

        if not data :
            break

        #Thisstatement will write the data into  a file
        f1.write(data)

        #This statement will  give a new line for each record.
        f1.write('\n')

print("data has been appended to file")
