-- PostgreSQL schema for PlantPulse
-- Creates the pgvector extension and the table used by the app.

CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS plant_knowledge (
    id BIGSERIAL PRIMARY KEY,
    plant_name TEXT NOT NULL,
    chunk_text TEXT NOT NULL,
    embedding VECTOR(384)
);

COMMENT ON TABLE plant_knowledge IS 'Stores plant care knowledge chunks and their vector embeddings for semantic search.';
COMMENT ON COLUMN plant_knowledge.plant_name IS 'Name of the plant or plant category.';
COMMENT ON COLUMN plant_knowledge.chunk_text IS 'Text content used for RAG and semantic search.';
COMMENT ON COLUMN plant_knowledge.embedding IS 'Embedding vector generated for semantic matching.';
