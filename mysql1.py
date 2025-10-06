import mysql.connector

mydb = mysql.connector.connect(host="localhost", user="root", password="aram090925")
cursor = mydb.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS school")
mydb = mysql.connector.connect(
    host="localhost", user="root", password="aram090925", database="school"
)
cursor = mydb.cursor()
cursor.execute(
    """
               CREATE TABLE IF NOT EXISTS student(
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50),
    age INT
               )
               """
)
cursor.execute("INSERT INTO student(name, age) VALUES('Aram', 16)")
mydb.commit()
cursor.execute("SELECT * FROM student")
for row in cursor.fetchall():
    print(row)
