from decouple import config


DB_NAME = config("dbname")
USER    = config("user")
PASS    = config("password")
HOST    = config("host")
PORT    = config("port")  

