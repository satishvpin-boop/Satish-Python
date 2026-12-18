#'mysql.connector ' is a module,which is a python driver fro connecting  to MYSQL database


import  mysql.connector

conn = mysql.connector.connect(user="root",password="root",database="nsr_db",host="localhost")
cur = conn.cursor()

SQL_QUERY = "INSERT INTO  customer (id,name,city)VALUES(%s, %s ,%s)"

while True:
    cust_id = input("Enter Customer ID:")
    cust_name = input("Enter Customer Name:")
    cust_mob = input("Enter City:")

    cur.execute(SQL_QUERY,(cust_id,cust_name,cust_city))
    conn.commit()

    print("Customer Record inserted successfully.")

    next_row = input("\nDo you want to continue? (Yes/No):")
    if  next_row.title() == "No":
         print ("Thank you!")
         break
conn.close() 
