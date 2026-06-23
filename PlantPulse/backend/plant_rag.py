from groq import Groq
import psycopg2
from sentence_transformers import SentenceTransformer

GROQ_API_KEY = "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"

model = SentenceTransformer("all-MiniLM-L6-v2")
client = Groq(api_key=GROQ_API_KEY)


def to_vector_string(vector):
    return "[" + ",".join(map(str, vector)) + "]"


def search_pgvector(question, top_k=5):
    query_embedding = model.encode(question).tolist()
    query_vector = to_vector_string(query_embedding)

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
        LIMIT %s;
    """, (query_vector, query_vector, top_k))

    results = cur.fetchall()

    cur.close()
    conn.close()

    return results


def generate_rag_answer(question):
    results = search_pgvector(question)

    context = "\n\n".join(
        [f"Plant: {r[0]}\nInfo: {r[1]}" for r in results]
    )

    prompt = f"""
You are PlantPulse, an intelligent indoor plant care assistant.

Use ONLY the context below to answer the user's question.

Context:
{context}

Question:
{question}

Answer clearly and practically.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
        max_tokens=500
    )

    answer = response.choices[0].message.content

    sources = [
        {
            "plant_name": r[0],
            "chunk_text": r[1],
            "distance": float(r[2])
        }
        for r in results
    ]

    return {
        "answer": answer,
        "sources": sources
    }


if __name__ == "__main__":
    question = "Which plants need indirect sunlight?"
    result = generate_rag_answer(question)

    print("\nANSWER:\n")
    print(result["answer"])

    print("\nSOURCES:\n")
    for source in result["sources"]:
        print(source["plant_name"], source["distance"])