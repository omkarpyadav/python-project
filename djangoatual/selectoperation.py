import mysql.connector

connection = mysql.connector.connect(
    host = 'localhost',
    database = 'batch_1278',
    user = 'root',
    password = 'root'
)
print("run successfully")
name="rajesh"
id=3
cursor=connection.cursor()
# cursor.execute("select*from student")
cursor.execute("update student set name=%s where id =%s",(name,id))
connection.commit()
print("record update succ")
# row=cursor.fetchone()
# while row:
#     print(row)
# rows=cursor.fetchall()

# for r in rows:
#     print(r)




# print("connected")
# if connection.is_connected():
#     print("connecte dto my sql data base")

# import sqlite3

# conn=sqlite3.connect("batch_1278")
# query="create table student"
# if conn:
#     print("connection to sql lite databse")