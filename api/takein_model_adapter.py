"""Serving adapter for Takein's fitted public-data task-exposure pipeline.

Keep model_pipeline.joblib outside version control unless the team explicitly
chooses to version the binary artifact. Load the pipeline at application startup.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

import joblib

DISCLOSURE = (
    "This is a general public-data task exposure signal. It is not a layoff "
    "prediction, ROI guarantee, or autonomous operational decision. A human "
    "must review the recommendation before any pilot decision."
)


class ModelInputError(ValueError):
    """Raised when a request lacks usable task text."""


def load_model(model_path: str | Path) -> Any:
    path = Path(model_path)
    if not path.is_file():
        raise FileNotFoundError(f"Model artifact not found: {path}")
    model = joblib.load(path)
    if not hasattr(model, "predict") or not hasattr(model, "predict_proba"):
        raise TypeError("Loaded artifact must provide predict and predict_proba methods.")
    return model


def predict_task_exposure(model: Any, task_text: str) -> dict[str, Any]:
    if not isinstance(task_text, str) or not task_text.strip():
        raise ModelInputError("task_text must be a non-empty string.")

    clean_text = task_text.strip()
    label = str(model.predict([clean_text])[0])
    probabilities = model.predict_proba([clean_text])[0]
    classes = [str(value) for value in model.classes_]
    class_probabilities = {
        class_name: float(probability)
        for class_name, probability in zip(classes, probabilities)
    }
    confidence = max(class_probabilities.values())

    return {
        "task_text": clean_text,
        "predicted_exposure_level": label,
        "class_probabilities": class_probabilities,
        "model_confidence": confidence,
        "disclosure": DISCLOSURE,
    }
