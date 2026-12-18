

import oracledb

oracledb.init_oracle_client(
    lib_dir=r"C:\Users\hp\Downloads\INSTAN_1\instantclient_23_0")

#connect is modle level  function  provided by oracledb module.

#conn = oracledb.connect("user/pwd@hostname:port number/service name")
conn = oracledb.connect("scott/tiger@localhost:1521/xe")

#A cursor is an object  used to excecute SQL statements

cur =conn.cursor()
sql = "select *  from dept"
cur.execute(sql)

for row in cur:
    print(row)
conn.close()

'''
what is lib_dir?
It tells Python where the Oracle Instant Client files are located .

scott      oracle  username
tiger      oracle password
localhost  database server hostname
1521       oracle listener port number
xe         oracle database service name
'''
