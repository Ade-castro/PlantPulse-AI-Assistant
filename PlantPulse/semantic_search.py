print("NEW VERSION LOADED")

import os

# for debugging pgvector query issues
print("PGHOST=", os.environ.get("PGHOST", "localhost"))

import psycopg2

from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

query = "plants that need indirect sunlight"
query_embedding = model.encode(query).tolist()

query_vector = "[" + ",".join(map(str, query_embedding)) + "]"
print("Query embedding dim:", len(query_embedding))

conn = psycopg2.connect(

    host="localhost",
    port=5434,
    database="plantsdb",
    user="postgres",
    password="postgres"
)

cur = conn.cursor()

cur.execute("""
    SELECT plant_name, chunk_text, embedding <=> %s::vector AS distance
    FROM plant_knowledge
    WHERE embedding IS NOT NULL
    ORDER BY embedding <=> %s::vector
    LIMIT 5;
""", (query_vector, query_vector))

rows = cur.fetchall()

print("RESULTS FOUND:", len(rows))

for row in rows:
    print("\nPlant:", row[0])
    print("Distance:", row[2])
    print("Text:", row[1])

cur.close()
conn.close()