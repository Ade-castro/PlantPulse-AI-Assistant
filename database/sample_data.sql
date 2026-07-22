-- Example data to load after the schema is created.
-- Replace these rows with your own plant care content as needed.

INSERT INTO plant_knowledge (plant_name, chunk_text, embedding)
VALUES
    (
        'Snake Plant',
        'Snake plants thrive in bright, indirect light and tolerate infrequent watering.',
        NULL
    ),
    (
        'Pothos',
        'Pothos prefers bright, indirect light and benefits from regular but moderate watering.',
        NULL
    );
