import psycopg2

conn = psycopg2.connect(
    host="localhost",
    user="postgres",
    password="aram090925",
)
conn.autocommit = True
cursor = conn.cursor()
cursor.close()
conn.close()

conn = psycopg2.connect(
    host="localhost", user="postgres", password="aram090925", dbname="school"
)
cursor = conn.cursor()

cursor.execute(
    """CREATE TABLE IF NOT EXISTS student(
               id SERIAL PRIMARY KEY,
               name VARCHAR(50),
               age INT
               )"""
)
cursor.execute("INSERT INTO student (name, age) VALUES (%s, %s)", ("Aram", 16))
conn.commit()
cursor.execute("SELECT * FROM student")
for row in cursor.fetchall():
    print(row)
