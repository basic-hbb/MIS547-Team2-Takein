# Reviewed training and original Mac evidence

This handoff preserves Ismail's reviewed, patched public-data scripts and supplied September 23 Mac records. It does not rerun training, change the serving artifact or establish cloud training. The October 1 isolated cloud helper was not started; a cloud rerun is deferred for the current deadline-focused handoff, not completed or confirmed waived by the instructor.

## Sources and provenance

- O*NET 29.1 [Task Statements](https://www.onetcenter.org/dl_files/database/db_29_1_text/Task%20Statements.txt), original local `data/Task_Statements.txt`.
- Global Automation Atlas [task-country labels Parquet](https://github.com/prashgarg/global-automation-atlas/raw/refs/heads/main/data_intermediate/task_country_labels_analysis.parquet), original local `data/task_country_labels_analysis.parquet`.
- USA filter: actual column `iso3`, value `USA`; extract contains only `task_id` and `exposure_level`.
- Direct alignment: O*NET `Task ID` to Atlas `task_id`; no separate Atlas task-metadata file or metadata join was shown in this implementation.

The original source-audit hashes are:

| File | SHA-256 |
|---|---|
| O*NET Task Statements | `fecdcda81a4b8a28e750a6c75ed8bf2d0a9b71186e5be37eec8dc6cef7985d1a` |
| Full Atlas Parquet | `c6d059cdf73796aa3a1f55e1548d1ffcbbcf8aecd6f62e81bd9f706cf201c84b` |
| USA CSV | `d0b0315b4ebed9e6a7f8fba98f299caeed15cc6383937d2258f226082e0e21cd` |

The Atlas `main` URL is mutable. The original downloader reuses an existing destination without enforcing its checksum and does not perform an atomic download. An interrupted download or changed upstream file must not be treated as the recorded source. Check file/schema/hash evidence before reuse. Do not silently accept a changed source, label or join. Hashes identify bytes, not a guarantee that labels measure Takein business outcomes.

## Actual preprocessing and training

The downloader reads the full Parquet into memory and filters the observed USA value. The reviewed trainer normalizes column names, converts IDs to nullable integers, strips text/label whitespace, removes missing/empty task or label rows, counts conflicts, deduplicates IDs and performs a one-to-one inner join sorted by task ID. Conflicting Atlas labels stop training. O*NET text conflicts would be resolved by the first row after logging their count; the original run reported zero such conflicts.

Recorded counts: O*NET 18,796 rows/unique IDs; Atlas USA 18,797; joined 18,776; unmatched O*NET 20, Atlas 21; no reported text/label conflicts. Joined class counts: 0 = 2,964; 1 = 4,880; 2 = 7,588; 3 = 3,344.

The trainer uses a stratified 80/20 row split with random state 547, giving 15,020 train and 3,756 test rows. Only training text fits the Pipeline: TF-IDF with lowercase, English stop words, 1-2 grams, min_df 1 and sublinear_tf true, followed by LogisticRegression(max_iter=2000, random_state=547). The obsolete multi_class argument is absent in the reviewed patched script. Labels remain numeric strings 0-3.

The fitted transformer and classifier are saved together. At inference, unseen words have no learned vocabulary features; task text with poor vocabulary overlap may yield weak evidence. No TF-IDF fit occurs per serving request. No fictional Takein ratings train this public-data model.

## Evidence and evaluation

Files in `training/evidence/` are copies of the supplied original Mac records, not regenerated results. Source audit describes the USA extraction; join audit includes its UTC creation time and counts; metrics/report/matrix describe the held-out split; sample inference and MODEL_CARD describe the original artifact. The script files were inspected for syntax and the confusion-matrix metrics recalculated; a complete new training run was not executed by the assistant.

| Measure | Original supplied Mac result |
|---|---:|
| Accuracy | 0.5950479233226837 |
| Macro F1 | 0.5559105168328011 |
| Weighted F1 | 0.5810656224949322 |
| Class 0 recall | 0.3625632377740304 |
| Class 2 recall | 0.8188405797101449 |

The recalculated matrix totals, per-class precision/recall/F1, macro/weighted scores and split/join counts agree with the supplied JSON. This is an internal-consistency check, not evidence of a new cloud-trained model.

Limitations: moderate/uneven class performance; a public exposure proxy rather than Takein-specific effectiveness; no verified identical-task-text overlap audit across train/test; no time/group split evaluation; no calibrated business/ROI probabilities; English task-text/O*NET domain mismatch for some fictional food-delivery opportunities. No data-source/target/split changes are silently introduced by documenting these limits.

## Dependency and artifact identity

Original recorded family: Python 3.13.15, pandas 3.0.6, scikit-learn 1.9.1, joblib 1.6.0, NumPy 2.5.3, scipy 1.18.1, pyarrow 25.0.1. `training/requirements.txt` pins these six core packages; it is not a complete transitive lock or a guarantee for every platform. The four serving scientific pins remain unchanged in `api/requirements.txt`.

Existing serving artifact: `models/takein_model_pipeline.joblib`, 6,046,796 bytes, Mac SHA-256 `db7a363e24b33e9c75b540ece62926ff24d998c82a90673b8cf0ba00e41cfd82`. Its digest was not independently recomputed from the cloud/GitHub binary in this handoff. A future reproduction may not be byte-identical across platforms or environments. Do not replace it merely because another joblib file exists.

## Optional reproduction, not tonight's task

These commands are a future reviewer procedure, not authorization to run the deferred cloud helper or retrain the live service. Use a new directory outside the repository so raw files, virtual environments and generated models cannot be accidentally staged in this handoff. Do not reuse or overwrite Ismail's original workspace.

From repository root in an authorized checkout:

```bash
REPO="$PWD"
RUN="$HOME/MIS547/takein-reproduction-$(date -u +%Y%m%dT%H%M%SZ)"
mkdir "$RUN" || exit 1
python3.13 -m venv "$RUN/.venv"
"$RUN/.venv/bin/python" -m pip install -r "$REPO/training/requirements.txt"
"$RUN/.venv/bin/python" -m pip check
cd "$RUN" || exit 1
"$RUN/.venv/bin/python" "$REPO/training/takein_download_and_prepare.py" --inspect
"$RUN/.venv/bin/python" "$REPO/training/takein_download_and_prepare.py" \
  --country-column iso3 --us-value USA
```

The downloader reads the full all-country file, so provision/observe memory before running; do not assume the serving host has unlimited capacity. Verify the three downloaded/extracted source digests before training:

```bash
"$RUN/.venv/bin/python" - <<'PY'
from pathlib import Path
import hashlib
expected = {
    'data/Task_Statements.txt': 'fecdcda81a4b8a28e750a6c75ed8bf2d0a9b71186e5be37eec8dc6cef7985d1a',
    'data/task_country_labels_analysis.parquet': 'c6d059cdf73796aa3a1f55e1548d1ffcbbcf8aecd6f62e81bd9f706cf201c84b',
    'data/atlas_us.csv': 'd0b0315b4ebed9e6a7f8fba98f299caeed15cc6383937d2258f226082e0e21cd',
}
for name, digest in expected.items():
    h = hashlib.sha256()
    with Path(name).open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    if h.hexdigest() != digest:
        raise SystemExit('Source digest mismatch: ' + name + '; stop for review.')
print('All three source digests match the original record.')
PY
```

Only after that verification succeeds, a separately authorized reproduction can run the unchanged trainer:

```bash
"$RUN/.venv/bin/python" "$REPO/training/takein_model_contingency_runner.py" \
  --onet data/Task_Statements.txt --atlas data/atlas_us.csv \
  --output artifacts --test-size 0.20 --random-state 547
```

Stop if a prior verification failed; do not paste later commands regardless of failure. This writes a separate candidate in the new external run directory. Check metrics, join audit, versions, elapsed time, saved-model load and limitations; do not assume success or promote it automatically. Promotion would require Ismail's approval, canonical records and fresh API/DB tests.

## Retraining and course boundary

No scheduled retraining job/cadence is deployed. Proposal for the final maintenance discussion: review on source/version changes or demonstrated quality/vocabulary drift, then retrain a separate candidate, compare documented evaluation, obtain human approval and smoke-test a deliberate promotion. This is not an approved calendar schedule or implemented automation.

The course expects DigitalOcean resources and a training/retraining explanation. Ismail reports instructor awareness/advice to use the contingency, but no explicit cloud-training waiver was inspected. The honest handoff is Mac-trained, DigitalOcean-served. Cloud training duration and peak training memory were not measured. The October 1 host snapshot (2 CPUs, 3.8 GiB RAM, 3.1 GiB available, 73 GB available disk) measures serving-host headroom, not training requirements. Do not substitute the helper's timeout limits for measured training duration.

No real Takein data, raw source tables, new model binary, private notes, credentials, .env or virtual environment are added by this training handoff. Public source access does not by itself establish redistribution/license terms; original raw files are omitted and source links/provenance are supplied.
