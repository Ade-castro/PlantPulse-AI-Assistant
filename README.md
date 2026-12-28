# PlantPulse AI Assistant

PlantPulse answers questions about indoor plant care in a chat window. It finds the most relevant notes in its own knowledge base first, then asks an LLM to answer using only those notes. Every answer lists the sources it used.

**Stack:** React, Material UI, FastAPI, PostgreSQL, pgvector, Sentence Transformers, Groq (Llama 3.3 70B)

## How it works

```mermaid
flowchart LR
    A[Question in React] --> B[FastAPI /ask]
    B --> C[Create an embedding]
    C --> D[Search pgvector for the 5 closest notes]
    D --> E[Llama 3.3 answers from those notes]
    E --> F[Answer and sources in the chat]
```

1. The question is turned into a 384 number vector with the `all-MiniLM-L6-v2` model.
2. PostgreSQL with pgvector finds the 5 plant notes closest in meaning, using cosine distance.
3. The LLM is told to use only those notes.
4. The chat shows the answer with each source and its distance, so you can see where it came from.

## Run it locally

You need Python 3.10 or newer, Node.js, PostgreSQL with the [pgvector](https://github.com/pgvector/pgvector) extension, and a free [Groq API key](https://console.groq.com).

**1. Get the code and install the packages**

```bash
git clone https://github.com/Ade-castro/PlantPulse-AI-Assistant.git
cd PlantPulse-AI-Assistant
pip install fastapi uvicorn groq psycopg2-binary sentence-transformers
```

**2. Set up the database**

The scripts expect PostgreSQL on port 5434 with user `postgres` and password `postgres`.

```bash
createdb -h localhost -p 5434 -U postgres plantsdb
psql -h localhost -p 5434 -U postgres -d plantsdb -f database/database_schema.sql
psql -h localhost -p 5434 -U postgres -d plantsdb -f database/sample_data.sql
python PlantPulse/generate_embeddings.py
```

The sample file has two plants to test with. Add your own rows to `plant_knowledge` for fuller answers, then run `generate_embeddings.py` again.

**3. Start the backend**

```bash
export GROQ_API_KEY=your_key_here     # Windows: set GROQ_API_KEY=your_key_here
cd PlantPulse/backend
uvicorn main:app --reload --port 8000
```

**4. Start the frontend** in a second terminal

```bash
cd PlantPulse/frontend
npm install
npm run dev
```

Open the address that Vite prints and ask something like "Which plants need indirect sunlight?"

## API

`POST /ask`

```json
{ "question": "Which plants need indirect sunlight?" }
```

The response has an `answer` and a list of `sources`, each with `plant_name`, `chunk_text` and `distance`.

## Project structure

| Path | What it does |
|---|---|
| `PlantPulse/backend/main.py` | FastAPI app with the `/ask` endpoint |
| `PlantPulse/backend/plant_rag.py` | Vector search, prompt and LLM call |
| `PlantPulse/generate_embeddings.py` | Creates embeddings for new notes |
| `PlantPulse/semantic_search.py` | Tests the search without the LLM |
| `PlantPulse/frontend/` | React chat interface |
| `database/` | Table schema and sample rows |
| `Indoor_Plant_Health_and_Growth_Factors.csv` | Plant health dataset, 1,000 records |

## Limits

- It is set up to run on one computer. The database settings are written in the code and the API accepts requests from any site, so both need changing before it goes online.
- Answers are only as good as the notes in the database.

## Author

Brighton Mukundwi, MS in Data Analytics and Visualization, Yeshiva University. [LinkedIn](https://www.linkedin.com/in/brighton-mukundwi-1609b0250)
