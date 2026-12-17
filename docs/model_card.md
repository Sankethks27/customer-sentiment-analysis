# Model Card – Customer Sentiment Analysis

## Model details
- Release: 1.0.0; model version 1.0.0.
- Model ID: `sgd_hinge_balanced__tfidf_unigram_bigram`; estimator `SGDClassifier`, class-balanced hinge loss.
- TF-IDF vectorizer, n-gram range [1, 2], 20,000 features.
- Input: review text only. Negative = rating 1–2, neutral = 3, positive = 4–5. Ratings, recommendations and title are excluded from features.
- Training 15,843; validation 3,395; independent test 3,396. Selection locked by Day 7; no post-test refit.

## Intended and out-of-scope use
Educational demo, aggregate feedback triage and exploration. Not a validated measure of actual emotion, professional advice or a basis for automated high-stakes individual decisions. Do not enter personal or confidential review text into the app.

## Evaluation
| Metric | Train | Validation | Independent test |
| --- | --- | --- | --- |
| Accuracy | 0.9463 | 0.8242 | 0.8245 |
| Balanced Accuracy | 0.9218 | 0.6357 | 0.6345 |
| Macro Precision | 0.8863 | 0.6285 | 0.6321 |
| Macro Recall | 0.9218 | 0.6357 | 0.6345 |
| Macro F1 | 0.9032 | 0.6320 | 0.6330 |
| Weighted F1 | 0.9471 | 0.8255 | 0.8233 |

| Sentiment | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| Negative | 0.5585 | 0.5915 | 0.5746 | 355 |
| Neutral | 0.4137 | 0.3844 | 0.3985 | 424 |
| Positive | 0.9242 | 0.9274 | 0.9258 | 2,617 |

Majority benchmark on the same test set: accuracy 0.7706, macro-F1 0.2901. See [evaluation metadata](../reports/155_final_deployment_metadata.json).

## Explainability
Class coefficient weights and additive local feature contributions. The class scores are signed, uncalibrated decision scores—not probabilities. Empty/invalid/overlong inputs are rejected; all-zero-feature inputs abstain. Feature contributions are associations, not causation.

## Limitations and maintenance
- **Rating-derived labels:** Not independently annotated customer sentiment or actual emotions. Collect and validate human-labeled examples.
- **Class imbalance and neutral/mixed reviews:** Minority sentiment performance is substantially lower than positive. Use human review for ambiguous feedback; track class-level recall and macro-F1.
- **Domain and temporal shift:** Historical clothing reviews may not represent other products, languages or dates. Evaluate new representative data before broader use.
- **Uncalibrated decision scores:** Scores are not probabilities or reliable confidence percentages. Only introduce calibration using separate appropriate evaluation data.
- **Training–validation gap:** Training macro-F1 exceeds validation macro-F1; generalization limits remain. Regularization, data expansion and leakage-safe future model comparison.
- **Sensitive learned terms or submitted text:** Normalization and pattern screening do not guarantee full de-identification. Review before release; avoid confidential text; restrict or remove if needed.
- **Fairness and external validation:** No formal fairness or external-market validation. Audit errors and subgroup performance on suitable authorized data.
- **Artifact trust and environment changes:** Joblib deserialization executes code; version changes can break compatibility. Use trusted hashes, pinned dependencies and new validation before updates.

## Artifact and deployment
- `models/final/final_sentiment_pipeline.joblib`
- SHA-256: `bfac7274bdcd8945f66f4d8595f16b3e5c79530be63b03a033912c0639d86c8b`
- Python 3.14.3; exact model library pins in [app requirements](../app/requirements.txt).
- Artifact byte-identical to the evaluated Day 8 pipeline; only load from a trusted and verified source.

[Open live Streamlit application](https://sanketh-customer-sentiment-analysis.streamlit.app/)

Day 9 manual verification recorded at 2026-12-17T09:47:38.655795+00:00; six pages, predictions, edge cases and visibility were recorded as checked.
