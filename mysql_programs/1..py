# mysql = module
#connector = class
#conect = method

#comments not copied ,copy it from someone ?????


import  mysql.connector

conn = mysql.connector.connect(user="root",password="root",database="nsr_db",host="localhost")
cur = conn.cursor()
sql ="select  *  from customer"
cur.execuet(sql)
#cur.execute("select *  from customer")

for row in cur :
    print (row)
conn.close() 

            
