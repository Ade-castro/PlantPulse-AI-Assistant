# Database setup

This folder contains PostgreSQL files that let you recreate the database structure used by PlantPulse.

## Files
- database_schema.sql: creates the `plant_knowledge` table and the required `vector` extension.
- sample_data.sql: example rows you can load after the schema is created.

## Setup
1. Make sure PostgreSQL is running.
2. Create the database if it does not exist:
   `createdb -h localhost -p 5434 -U postgres plantsdb`
3. Load the schema:
   `psql -h localhost -p 5434 -U postgres -d plantsdb -f database/database_schema.sql`
4. Optionally load the sample rows:
   `psql -h localhost -p 5434 -U postgres -d plantsdb -f database/sample_data.sql`

## Notes
- The live PostgreSQL database itself is not stored in Git.
- Only the schema and setup scripts are versioned here.
