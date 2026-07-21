from __future__ import annotations

import psycopg2
from sentence_transformers import SentenceTransformer


def semantic_search(query: str, top_k: int = 5):
    # Connection settings must match your other scripts
    conn = psycopg2.connect(
        host="localhost",
        port=5434,
        database="plantsdb",
        user="postgres",
        password="postgres",
    )

    try:
        cur = conn.cursor()

        model = SentenceTransformer("all-MiniLM-L6-v2")
        query_embedding = model.encode(query).tolist()

        # Your DB column is pgvector vector(384), so use vector(384) casting.
        dim = 384

        cur.execute(
            f"""
            SELECT
                id,
                plant_name,
                chunk_text,
                (embedding <=> %s::vector({dim})) AS distance
            FROM plant_knowledge
            WHERE embedding IS NOT NULL
            ORDER BY embedding <=> %s::vector({dim})
            LIMIT %s;
            """,
            (query_embedding, query_embedding, top_k),
        )

        rows = cur.fetchall()
        return rows

    finally:
        conn.close()


if __name__ == "__main__":
    query = "plants that need indirect sunlight"
    results = semantic_search(query, top_k=5)

    print(f"Query: {query}")
    print(f"RESULTS FOUND: {len(results)}")

    for i, (row_id, plant_name, chunk_text, distance) in enumerate(results, start=1):
        print(f"\n{i}. id={row_id} plant_name={plant_name} distance={distance:.6f}")
        print(f"   {chunk_text}")

