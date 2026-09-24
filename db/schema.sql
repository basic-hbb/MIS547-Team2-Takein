-- Takein POC schema: exactly two tables.
-- assessments  -> the fictional task request as submitted
-- recommendations -> the (currently temporary) model/recommendation result

CREATE TABLE IF NOT EXISTS assessments (
    id SERIAL PRIMARY KEY,
    task_text TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS recommendations (
    id SERIAL PRIMARY KEY,
    assessment_id INTEGER NOT NULL UNIQUE REFERENCES assessments(id),
    model_status TEXT NOT NULL,          -- e.g. "stub_pending_model"
    exposure_level INTEGER NOT NULL,     -- temporary hard-coded value for now
    recommendation TEXT NOT NULL,
    human_review_required BOOLEAN NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
