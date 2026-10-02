#!/usr/bin/env python3
"""Train Takein's approved public-data baseline and write integration artifacts.

Example:
python takein_model_contingency_runner.py \
  --onet data/Task_Statements.txt \
  --atlas data/atlas_us.csv \
  --output artifacts
"""
from __future__ import annotations

import argparse
import json
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline


def read_table(path: Path) -> pd.DataFrame:
    suffixes = "".join(path.suffixes).lower()
    if suffixes.endswith(".parquet"):
        return pd.read_parquet(path)
    if suffixes.endswith(".csv") or suffixes.endswith(".csv.gz"):
        return pd.read_csv(path, low_memory=False)
    if suffixes.endswith(".tsv") or suffixes.endswith(".txt"):
        return pd.read_csv(path, sep="\t", low_memory=False)
    raise ValueError(f"Unsupported file type: {path}")


def normalized_columns(df: pd.DataFrame) -> dict[str, str]:
    return {str(c).strip().lower().replace(" ", "_").replace("-", "_"): c for c in df.columns}


def require_column(df: pd.DataFrame, canonical: str) -> str:
    cols = normalized_columns(df)
    if canonical not in cols:
        raise ValueError(f"Required column '{canonical}' was not found. Available columns: {list(df.columns)}")
    return cols[canonical]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--onet", required=True, type=Path, help="O*NET 29.1 Task Statements CSV/TSV/TXT")
    parser.add_argument("--atlas", required=True, type=Path, help="Global Automation Atlas U.S. label table CSV or Parquet")
    parser.add_argument("--output", default=Path("artifacts"), type=Path)
    parser.add_argument("--test-size", default=0.20, type=float)
    parser.add_argument("--random-state", default=547, type=int)
    args = parser.parse_args()

    if not 0 < args.test_size < 0.5:
        raise ValueError("--test-size must be between 0 and 0.5")
    args.output.mkdir(parents=True, exist_ok=True)

    onet = read_table(args.onet)
    atlas = read_table(args.atlas)
    onet_task_id = require_column(onet, "task_id")
    onet_task = require_column(onet, "task")
    atlas_task_id = require_column(atlas, "task_id")
    atlas_label = require_column(atlas, "exposure_level")

    onet_clean = onet[[onet_task_id, onet_task]].rename(columns={onet_task_id: "task_id", onet_task: "task"}).copy()
    atlas_clean = atlas[[atlas_task_id, atlas_label]].rename(columns={atlas_task_id: "task_id", atlas_label: "exposure_level"}).copy()
    onet_clean["task_id"] = pd.to_numeric(onet_clean["task_id"], errors="coerce").astype("Int64")
    atlas_clean["task_id"] = pd.to_numeric(atlas_clean["task_id"], errors="coerce").astype("Int64")
    onet_clean["task"] = onet_clean["task"].astype("string").str.strip()
    atlas_clean["exposure_level"] = atlas_clean["exposure_level"].astype("string").str.strip()

    onet_clean = onet_clean.dropna(subset=["task_id", "task"]).query("task != ''")
    atlas_clean = atlas_clean.dropna(subset=["task_id", "exposure_level"]).query("exposure_level != ''")

    task_text_conflicts = int(onet_clean.groupby("task_id")["task"].nunique().gt(1).sum())
    label_conflicts = int(atlas_clean.groupby("task_id")["exposure_level"].nunique().gt(1).sum())
    if label_conflicts:
        raise ValueError(f"Atlas has {label_conflicts} task_id values with multiple exposure_level labels. Filter the input to one U.S. label per task before training.")

    onet_unique = onet_clean.drop_duplicates(subset=["task_id", "task"]).drop_duplicates(subset=["task_id"], keep="first")
    atlas_unique = atlas_clean.drop_duplicates(subset=["task_id"], keep="first")
    joined = onet_unique.merge(atlas_unique, how="inner", on="task_id", validate="one_to_one")
    joined = joined.sort_values("task_id").reset_index(drop=True)
    if joined.empty:
        raise ValueError("The task_id join produced zero rows. Confirm the exact O*NET 29.1 and Atlas U.S. files.")
    if joined["exposure_level"].nunique() < 2:
        raise ValueError("At least two exposure_level classes are required for multiclass classification.")
    class_counts = joined["exposure_level"].value_counts().sort_index()
    if class_counts.min() < 2:
        raise ValueError("Every exposure_level class needs at least two rows for a stratified train/test split.")

    audit = {
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "onet_source": str(args.onet),
        "atlas_source": str(args.atlas),
        "join_key": "task_id",
        "target_label": "exposure_level",
        "onet_raw_rows": int(len(onet)),
        "atlas_raw_rows": int(len(atlas)),
        "onet_clean_rows": int(len(onet_clean)),
        "atlas_clean_rows": int(len(atlas_clean)),
        "onet_unique_task_ids": int(onet_unique["task_id"].nunique()),
        "atlas_unique_task_ids": int(atlas_unique["task_id"].nunique()),
        "joined_rows": int(len(joined)),
        "onet_unmatched_task_ids": int(len(set(onet_unique.task_id) - set(atlas_unique.task_id))),
        "atlas_unmatched_task_ids": int(len(set(atlas_unique.task_id) - set(onet_unique.task_id))),
        "onet_task_text_conflicts_resolved_by_first_row": task_text_conflicts,
        "atlas_label_conflicts": label_conflicts,
        "class_counts": {str(k): int(v) for k, v in class_counts.items()},
    }
    joined.to_csv(args.output / "clean_model_dataset.csv", index=False)
    (args.output / "join_audit.json").write_text(json.dumps(audit, indent=2), encoding="utf-8")

    X_train, X_test, y_train, y_test = train_test_split(
        joined["task"], joined["exposure_level"], test_size=args.test_size,
        random_state=args.random_state, stratify=joined["exposure_level"]
    )
    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(lowercase=True, stop_words="english", ngram_range=(1, 2), min_df=1, sublinear_tf=True)),
        ("classifier", LogisticRegression(max_iter=2000, random_state=args.random_state)),
    ])
    pipeline.fit(X_train, y_train)
    predictions = pipeline.predict(X_test)
    labels = sorted(joined["exposure_level"].astype(str).unique())

    metrics = {
        "accuracy": float(accuracy_score(y_test, predictions)),
        "macro_f1": float(f1_score(y_test, predictions, average="macro", zero_division=0)),
        "weighted_f1": float(f1_score(y_test, predictions, average="weighted", zero_division=0)),
        "training_rows": int(len(X_train)),
        "test_rows": int(len(X_test)),
        "labels": labels,
        "random_state": args.random_state,
        "test_size": args.test_size,
    }
    report = classification_report(y_test, predictions, labels=labels, output_dict=True, zero_division=0)
    matrix = confusion_matrix(y_test, predictions, labels=labels)
    pd.DataFrame(matrix, index=labels, columns=labels).rename_axis("actual\\predicted").to_csv(args.output / "confusion_matrix.csv")
    (args.output / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    (args.output / "classification_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    joblib.dump(pipeline, args.output / "model_pipeline.joblib")

    example_task = "Classify and route incoming support requests to the appropriate human team."
    prediction = str(pipeline.predict([example_task])[0])
    probabilities = pipeline.predict_proba([example_task])[0]
    example = {
        "task_text": example_task,
        "predicted_exposure_level": prediction,
        "class_probabilities": {str(label): float(p) for label, p in zip(pipeline.classes_, probabilities)},
        "disclosure": "This is a general public-data task exposure signal. It is not a layoff prediction, ROI guarantee, or autonomous operational decision.",
    }
    (args.output / "sample_inference.json").write_text(json.dumps(example, indent=2), encoding="utf-8")
    model_card = f"""# Takein Baseline Model Card

## Established decision
- Training sources: O*NET 29.1 Task Statements and Global Automation Atlas U.S. data.
- Join key: `task_id`.
- Target: Atlas `exposure_level`.
- Baseline: TF-IDF task text plus multiclass logistic regression.

## Reproducibility
Run this script with the exact source files recorded in `join_audit.json`. The fitted pipeline is `model_pipeline.joblib` and must be loaded by the FastAPI service without retraining at request time.

## Evaluation
- Joined rows: {len(joined)}
- Train/test split: {len(X_train)}/{len(X_test)}
- Accuracy: {metrics['accuracy']:.4f}
- Macro F1: {metrics['macro_f1']:.4f}
- Weighted F1: {metrics['weighted_f1']:.4f}

See `classification_report.json` and `confusion_matrix.csv` for per-class results.

## Limitations
The model predicts a public-data exposure category for task text. It does not predict individual employee outcomes, layoffs, Takein ROI, or whether an operational change should be made. Takein's business prioritization uses separate, clearly fictional, human-reviewed assessment inputs.

## Environment
- Python: {platform.python_version()}
- pandas: {pd.__version__}
- scikit-learn: {sklearn.__version__}
"""
    (args.output / "MODEL_CARD.md").write_text(model_card, encoding="utf-8")
    print(json.dumps({"status": "success", "output": str(args.output), "metrics": metrics}, indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(json.dumps({"status": "failed", "error": str(exc)}, indent=2), file=sys.stderr)
        raise
