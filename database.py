from sqlalchemy import (
    create_engine,URL,MetaData,text,
    Table,Column,INTEGER,String,insert,select
)
from config import DB_NAME,USER,PASS,HOST,PORT


url_object = URL.create(
    "postgresql+psycopg2",
    username = USER,
    password=PASS,
    host=HOST,
    port=PORT,
    database=DB_NAME
) 

engine = create_engine(url_object)

meta = MetaData()  # jadvallarni yaratib beradi,


users = Table(
    'users',
    meta,
    Column('id', INTEGER(),primary_key=True),
    Column('first_name',String,nullable=False),
    Column('last_name',String),
    Column('age',INTEGER,nullable=False),
    Column('email',String),
)

meta.create_all(engine)


with engine.connect() as conn:
    stmt = insert(users).values(first_name="Ali",age=25,email="ali@gmail.com")

    conn.execute(stmt)
    conn.commit()


with engine.connect() as conn:
    stmt = select(users).where(users.c.id == 4)
    
    result = conn.execute(stmt)
    
    for row in result:
        print(row)

# Documentation -> https://docs.sqlalchemy.org/en/20/tutorial/data_select.html#selecting-from-labeled-sql-expressions