import oracledb

oracledb.init_oracle_client(
    lib_dir=r"C:\Users\hp\Downloads\INSTAN_1\instantclient_23_0")

#syntax to connect database :
#conn = oracledb.connect("username/password@hostname:port_number/seervice



conn = oracledb.connect("scott/tiger@localhost:1521/xe")
cur =conn.cursor()
sql = "insert into  customer values ('HEMANTH',2,'BNG')"
cur.execute(sql)
conn.commit()
conn.close()
print("Record inserted successfully!")
