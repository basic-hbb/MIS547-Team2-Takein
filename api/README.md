# Takein Recommendation API (POC)

Minimal local FastAPI app that accepts one fictional Takein task request,
returns a temporary recommendation (Manny's model isn't connected yet),
and stores both the request and the result in PostgreSQL.

Flow: fictional request -> API -> temporary model result -> recommendation -> PostgreSQL record

## Setup

1. Create the database and user in PostgreSQL:
   ```sql
   CREATE USER takein_user WITH PASSWORD 'takein_pass';
   CREATE DATABASE takein_db OWNER takein_user;
   ```

2. From this `api/` folder, create a virtual environment and install dependencies:
   ```bash
   python3 -m venv venv
   source venv/bin/activate        # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Copy `.env.example` (in the project root) to `.env` inside this `api/`
   folder and fill in your real `DATABASE_URL`. Never commit `.env` --
   it's already covered by `.gitignore`.
   ```bash
   cp ../.env.example .env
   ```
   Example value for local Postgres:
   ```
   DATABASE_URL=postgresql://takein_user:takein_pass@localhost:5432/takein_db
   ```

## Run

```bash
uvicorn main:app --reload
```

The app creates the `assessments` and `recommendations` tables
automatically on startup if they don't already exist (same schema as
`db/schema.sql`).

## Endpoints

- `GET /health` -> `{"status": "ok"}`
- `POST /recommendations` -> accepts one task, returns a temporary
  recommendation, and stores both the request and result in Postgres.

## Test it

```bash
curl -X POST "http://127.0.0.1:8000/recommendations" \
  -H "Content-Type: application/json" \
  -d '{"task_text":"Read incoming customer support requests and route them to the correct team."}'
```

Expected response:
```json
{
  "model_status": "stub_pending_model",
  "exposure_level": 2,
  "recommendation": "Temporary test recommendation. The final model is not connected yet.",
  "human_review_required": true
}
```

Or use the interactive docs at `http://127.0.0.1:8000/docs`.

## Replacing the temporary model

Only `get_temporary_result()` in `main.py` needs to change once Manny's
saved model is ready. Keep the same signature (task text in, a dict with
`model_status`, `exposure_level`, `recommendation`, and
`human_review_required` out) -- nothing else in the API or database
structure should need to change.

## Logging

The app logs only:
- Request received
- Recommendation completed
- Validation error (if any)
- Database error (if any)

It never logs the database URL, password, or full request bodies.
