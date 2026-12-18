import oracledb

oracledb.init_oracle_client(
    lib_dir=r"C:\Users\hp\Downloads\INSTAN_1\instantclient_23_0")

conn = oracledb.connect("scott/tiger@localhost:1521/xe")
cur =  conn.cursor()
sql = "insert into  customer (id,name,city) values (:cid,:cname,:ccity)" # these are parameters

while True :
    cust_id  = input("Enter Customer ID:")
    cust_name = input("Enter Customer Name:")
    cust_city =input("Enter City:")

    cur.execute(sql,{'cid':cust_id,'cname':cust_name,'ccity':cust_city})
    conn.commit()
    print("Row inserted successfully.")

    next_row = input("Do you  want to continue? (Yes/No):")

    if next_row.title() != "Yes":
        print("Thank  You!")
        break
conn.close()
