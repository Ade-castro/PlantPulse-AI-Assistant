import psycopg2
from sentence_transformers import SentenceTransformer

conn = psycopg2.connect(
    host="localhost",
    port=5434,
    database="plantsdb",
    user="postgres",
    password="postgres"
)

cur = conn.cursor()

model = SentenceTransformer("all-MiniLM-L6-v2")

cur.execute("""
    SELECT id, chunk_text
    FROM plant_knowledge
    WHERE embedding IS NULL;
""")

rows = cur.fetchall()
print(f"Rows to embed: {len(rows)}")

for row_id, chunk_text in rows:
    embedding = model.encode(chunk_text).tolist()

    cur.execute(
        """
        UPDATE plant_knowledge
        SET embedding = %s
        WHERE id = %s;
        """,
        (embedding, row_id)
    )

conn.commit()

cur.close()
conn.close()

print("Embeddings generated and saved successfully.")