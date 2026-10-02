# Takein Baseline Model Card

## Established decision
- Training sources: O*NET 29.1 Task Statements and Global Automation Atlas U.S. data.
- Join key: `task_id`.
- Target: Atlas `exposure_level`.
- Baseline: TF-IDF task text plus multiclass logistic regression.

## Reproducibility
Run this script with the exact source files recorded in `join_audit.json`. The fitted pipeline is `model_pipeline.joblib` and must be loaded by the FastAPI service without retraining at request time.

## Evaluation
- Joined rows: 18776
- Train/test split: 15020/3756
- Accuracy: 0.5950
- Macro F1: 0.5559
- Weighted F1: 0.5811

See `classification_report.json` and `confusion_matrix.csv` for per-class results.

## Limitations
The model predicts a public-data exposure category for task text. It does not predict individual employee outcomes, layoffs, Takein ROI, or whether an operational change should be made. Takein's business prioritization uses separate, clearly fictional, human-reviewed assessment inputs.

## Environment
- Python: 3.13.15
- pandas: 3.0.6
- scikit-learn: 1.9.1
