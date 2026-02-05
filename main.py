
# databaseni psycopg2 bilan iwlatish 

from psycopg2.pool import SimpleConnectionPool
from datetime import date

from decouple import config

pool = SimpleConnectionPool(
    minconn=1,
    maxconn=5,
    dbname=config("dbname"),
    user=config("user"),
    password=config("password"),
    host=config("host"),
    port=config("port")
)

conection = pool.getconn()

cursor = conection.cursor()

cursor.execute("DROP TABLE IF EXISTS tasks")

cursor.execute("""
   CREATE TABLE tasks(
       id SERIAL PRIMARY KEY,
       title VARCHAR(50) NOT NULL,
       description TEXT,
       due_date DATE NOT NULL,
       created_at DATE NOT NULL
       );
   """)

due_date = date(year=2026,month=3,day=15)
created_date = date.today()

cursor.execute("""
    INSERT INTO tasks(title,description,due_date,created_at)
    
    VALUES (%s,%s,%s,%s)""",
    ("Kitob o'qish","Ertaga 2 maxal",due_date,created_date))

cursor.execute("""
    INSERT INTO tasks(title,description,due_date,created_at)
    
    VALUES (%s,%s,%s,%s)""",
    ("Backend lesson","Ertaga 2 soat dars voqtidan keyin",due_date,created_date))

cursor.execute("""
    INSERT INTO tasks(title,description,due_date,created_at)
    
    VALUES (%s,%s,%s,%s)""",
    ("Yugurish","Ertaga ertalab voxli",due_date,created_date))


cursor.execute("SELECT * FROM tasks;")

rows=cursor.fetchall()

for row in rows:
    
    print(row)




conection.commit()

cursor.close()
conection.close()