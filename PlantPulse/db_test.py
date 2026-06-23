import psycopg2

conn = psycopg2.connect(
    host="localhost",
    port=5434,
    database="plantsdb",
    user="postgres",
    password="postgres"
)

cur = conn.cursor()

cur.execute("SELECT COUNT(*) FROM plant_knowledge;")

print(cur.fetchone())

cur.close()
conn.close()