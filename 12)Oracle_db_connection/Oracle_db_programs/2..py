import oracledb

oracledb.init_oracle_client(
    lib_dir=r"C:\Users\hp\Downloads\INSTAN_1\instantclient_23_0")

ora_user = "scott"
ora_pwd = "tiger"
ora_host = "localhost" #hostname (server name) : where oracle database running
ora_port = 1521 # port number on which the oracle listener is listening
                # for incoming  connection requests.
ora_dsn = "xe"  #Database service name of the database instance

conn = oracledb.connect(f"{ora_user}/{ora_pwd}@{ora_host}:{ora_port}/{ora_dsn}")
cur = conn.cursor()
cur.execute("select *  from  dept")


for row in  cur :
    print(row)
conn.close()
