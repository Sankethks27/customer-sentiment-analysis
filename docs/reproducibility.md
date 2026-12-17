# Reproducibility and Deployment Guide

## Environment
Python 3.14.3; use the original interpreter and the pinned [analysis requirements](../requirements.txt) and [app requirements](../app/requirements.txt). These are direct project pins, not a complete transitive lockfile.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
```

Use the same Python major/minor and library versions for the model. Do not use untrusted joblib files or silently upgrade scikit-learn before loading.

## Source and data boundaries
Download the authorized original dataset from [Kaggle](https://www.kaggle.com/datasets/nicapotato/womens-ecommerce-clothing-reviews) and place it in `data/raw/womens_clothing_reviews.csv`. Raw file SHA-256: `bd93cc515747ad1f87b8bc863c9e40da758509e6db6506a96d06976e61e36ee0`. Validate against the Day 1 report before any retraining. Fixed stratified partitions use random state 42; duplicate normalized text groups are resolved before splitting. Record the environment and exact split fingerprints. Labels are rating proxies.

Review the ten notebooks in order. Do **not** rerun Days 1–9 in the released working directory merely to view results: that can overwrite frozen artifacts or reset the Day 9 deployment record. Reproduce in a separate local working copy and compare outputs; byte-identical retraining across platforms is not guaranteed. Day 10 only reconciles saved aggregates and checks release file integrity. Local datasets are ignored by Git, and the notebook checks fingerprints when present.

## Run the application locally
```powershell
python -m streamlit run app/app.py
```

For the public route the exact authorized model is tracked; for a restricted route use the authorized local artifact and a separate private deployment repository. Ensure `app/assets/dashboard.json`, `app/requirements.txt`, `.streamlit/config.toml`, and `src/` are present. Verify the release hashes against [Day 9 metadata](../reports/180_day9_summary.json). No raw dataset is required for inference.

[Open live Streamlit application](https://sanketh-customer-sentiment-analysis.streamlit.app/)

Day 9 manual verification recorded at 2026-12-17T09:47:38.655795+00:00; six pages, predictions, edge cases and visibility were recorded as checked.

## Governance
Keep raw/processed data, intermediate models, vocabulary review, approvals, individual test predictions, secrets and private URLs local. The fitted vocabulary itself needs permission and human review before redistribution. Any app/model/dependency change requires revalidation and review before a new release. For cloud testing check all six pages, a synthetic review, empty/unknown text handling, decision score interpretation, fingerprint and visibility.
