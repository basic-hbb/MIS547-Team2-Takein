"""
Takein POC API.

Flow: fictional request -> API -> temporary (later: real) model result
      -> recommendation -> PostgreSQL record -> JSON response.

Manny's saved model will later replace only get_temporary_result() below.
The endpoint, request/response shape, and database structure should not
need to change when that happens.
"""

import logging
import os

import psycopg2
import psycopg2.extras
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

load_dotenv()

# ---------------------------------------------------------------------------
# Logging: safe, minimal. Never log the DATABASE_URL, passwords, or request
# bodies verbatim -- just enough to trace what happened.
# ---------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)
logger = logging.getLogger("takein_api")

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError(
        "DATABASE_URL is not set. Copy .env.example to .env and fill it in."
    )

app = FastAPI(title="Takein Recommendation API (POC)")


def get_connection():
    """One short-lived connection per request -- simplest thing that works for a POC."""
    return psycopg2.connect(DATABASE_URL)


def init_db() -> None:
    """Create the two tables on startup if they don't exist yet."""
    schema = """
    CREATE TABLE IF NOT EXISTS assessments (
        id SERIAL PRIMARY KEY,
        task_text TEXT NOT NULL,
        created_at TIMESTAMPTZ NOT NULL DEFAULT now()
    );

    CREATE TABLE IF NOT EXISTS recommendations (
        id SERIAL PRIMARY KEY,
        assessment_id INTEGER NOT NULL UNIQUE REFERENCES assessments(id),
        model_status TEXT NOT NULL,
        exposure_level INTEGER NOT NULL,
        recommendation TEXT NOT NULL,
        human_review_required BOOLEAN NOT NULL,
        created_at TIMESTAMPTZ NOT NULL DEFAULT now()
    );
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(schema)
        conn.commit()


@app.on_event("startup")
def on_startup():
    init_db()
    logger.info("Startup complete. Tables verified/created.")


# ---------------------------------------------------------------------------
# Request / response models
# ---------------------------------------------------------------------------
class TaskRequest(BaseModel):
    task_text: str = Field(..., min_length=1, description="Fictional task description")


class RecommendationResponse(BaseModel):
    model_status: str
    exposure_level: int
    recommendation: str
    human_review_required: bool


# ---------------------------------------------------------------------------
# Temporary model result -- REPLACE THIS FUNCTION ONLY once Manny's saved
# model is ready. Keep the same signature (str in, dict out).
# ---------------------------------------------------------------------------
def get_temporary_result(task_text: str) -> dict:
    return {
        "model_status": "stub_pending_model",
        "exposure_level": 2,
        "recommendation": "Temporary test recommendation. The final model is not connected yet.",
        "human_review_required": True,
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/recommendations", response_model=RecommendationResponse)
def create_recommendation(payload: TaskRequest):
    logger.info("Request received.")

    try:
        result = get_temporary_result(payload.task_text)
    except Exception:
        logger.exception("Validation error while building recommendation.")
        raise HTTPException(status_code=400, detail="Could not process task_text.")

    try:
        with get_connection() as conn:
            with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
                # 1. Save the assessment
                cur.execute(
                    "INSERT INTO assessments (task_text) VALUES (%s) RETURNING id;",
                    (payload.task_text,),
                )
                assessment_id = cur.fetchone()["id"]

                # 2 & 3. Save the (temporary) recommendation
                cur.execute(
                    """
                    INSERT INTO recommendations
                        (assessment_id, model_status, exposure_level,
                         recommendation, human_review_required)
                    VALUES (%s, %s, %s, %s, %s);
                    """,
                    (
                        assessment_id,
                        result["model_status"],
                        result["exposure_level"],
                        result["recommendation"],
                        result["human_review_required"],
                    ),
                )
            conn.commit()
    except Exception:
        logger.exception("Database error while saving assessment/recommendation.")
        raise HTTPException(status_code=500, detail="Database error.")

    logger.info("Recommendation completed.")

    # 4. Return the JSON response
    return result
