"""Takein API: task-exposure inference with fictional request persistence.

This milestone does not implement fictional business-priority ranking.
"""
from contextlib import asynccontextmanager, closing
import logging
import os
from pathlib import Path

import psycopg2
import psycopg2.extras
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator

if __package__:
    from .takein_model_adapter import load_model, predict_task_exposure
else:
    from takein_model_adapter import load_model, predict_task_exposure

API_DIR = Path(__file__).resolve().parent
load_dotenv(API_DIR / ".env")
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger("takein_api")
DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is not set. Configure it without committing credentials.")

MODEL_PATH = Path(os.getenv("MODEL_PATH", "models/takein_model_pipeline.joblib"))
if not MODEL_PATH.is_absolute():
    MODEL_PATH = API_DIR.parent / MODEL_PATH


def get_connection():
    return psycopg2.connect(DATABASE_URL)


def init_db() -> None:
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
    with closing(get_connection()) as conn:
        with conn:
            with conn.cursor() as cur:
                cur.execute(schema)


@asynccontextmanager
async def lifespan(application: FastAPI):
    try:
        application.state.model = load_model(MODEL_PATH)
    except Exception:
        logger.error("Model startup failed; verify trusted artifact and dependency versions.")
        raise RuntimeError("Model startup failed; no temporary result will be substituted.") from None
    try:
        init_db()
    except Exception:
        logger.error("Database startup failed.")
        raise RuntimeError("Database startup failed; check configuration privately.") from None
    logger.info("Startup complete: model loaded and tables initialized.")
    try:
        yield
    finally:
        application.state.model = None


app = FastAPI(title="Takein Recommendation API (POC)", lifespan=lifespan)


class TaskRequest(BaseModel):
    task_text: str = Field(..., min_length=1, description="Fictional task description")

    @field_validator("task_text")
    @classmethod
    def usable_text(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("task_text must contain non-whitespace text.")
        return value


class RecommendationResponse(BaseModel):
    model_status: str
    exposure_level: int
    recommendation: str
    human_review_required: bool


def get_model_result(task_text: str) -> dict:
    model = getattr(app.state, "model", None)
    if model is None:
        raise HTTPException(status_code=503, detail="Model is unavailable.")
    try:
        prediction = predict_task_exposure(model, task_text)
        exposure_level = int(prediction["predicted_exposure_level"])
        if exposure_level not in (0, 1, 2, 3):
            raise ValueError("Unexpected exposure label.")
    except Exception:
        logger.error("Model inference failed.")
        raise HTTPException(status_code=500, detail="Model inference failed.") from None
    return {
        "model_status": "trained_model",
        "exposure_level": exposure_level,
        "recommendation": (
            "Human review required: this is a general public-data task-exposure estimate. "
            "Consider it alongside fictional Takein workload, value, readiness, and risk. "
            "This endpoint does not yet calculate business priority or routing categories."
        ),
        "human_review_required": True,
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/recommendations", response_model=RecommendationResponse)
def create_recommendation(payload: TaskRequest):
    logger.info("Request received.")
    result = get_model_result(payload.task_text)
    try:
        with closing(get_connection()) as conn:
            with conn:
                with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
                    cur.execute(
                        "INSERT INTO assessments (task_text) VALUES (%s) RETURNING id;",
                        (payload.task_text,),
                    )
                    assessment_id = cur.fetchone()["id"]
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
    except Exception:
        logger.error("Database error while saving assessment/recommendation.")
        raise HTTPException(status_code=500, detail="Database error.") from None
    logger.info("Recommendation completed.")
    return result
