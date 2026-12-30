import mysql.connector as c
# rint("Success")
con=c.connect(
    host='localhost',
    user='root',
    password='ashwini21',
    database='PythonDatabase'
)
# if con.is_connected:
#     print("SuccessFully Connect")
# else:
#     print("Failed")
cur=con.cursor()
# cur.execute("Create Database PythonDatabase")
# cur.execute("create table emp(eid int,name varchar(20))")
# cur.execute("Show Tables")
# for i in cur:
#     print(i)
qur="insert into emp value(%s,%s)"
#value=(1,"Ash")
#val2=(2,"Vaisha"),(3,"Arti")
val2=(4,"pqr"),(5,"abc")
#cur.execute(qur,value)
# cur.executemany(qur,val2)
# con.commit()
# print(cur.rowcount,"Row is  affected")

# cur.execute("select * from emp")
# d=cur.fetchone(3)
#d=cur.fetchmany(3)
#d=cur.fetchall()
#for i in d:
# print(d)
# q="update emp set name=%s where eid=%s"
# cur.execute(q,("addy",4))
# print(cur.rowcount,"Row is  affected")
# con.commit()

q="delete from emp where eid=%s"
cur.execute(q,(5,))
print(cur.rowcount,"Row is  affected")
con.commit()