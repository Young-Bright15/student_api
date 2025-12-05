import psycopg2

conn= psycopg2.connect(
    host="localhost",
    database="student_db",
    user="bright",
    password="Gallisman1490?"
)

cur = conn.cursor()
cur.execute("SELECT version();")
print(cur.fetchone())

cur.close()
conn.close()