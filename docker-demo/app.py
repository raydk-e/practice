import os
import time
import psycopg2

db_host = os.getenv("DB_HOST", "db")
db_name = os.getenv("DB_NAME", "app_db")
db_user = os.getenv("DB_USER", "postgres")
db_pass = os.getenv("DB_PASS", "secret")

time.sleep(3)

con = psycopg2.connect(host = db_host, database = db_name, user = db_user, password = db_pass)

cur = con.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS greetings (message TEXT);")
cur.execute("INSERT INTO greetings(message) VALUES ('Hello From Docker Compose');")
con.commit()

cur.execute("SELECT * FROM greetings LIMIT 1;")

print("From Database the output is : ", cur.fetchone()[0])

cur.close()
con.close()
