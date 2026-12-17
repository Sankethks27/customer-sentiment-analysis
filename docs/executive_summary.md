# Executive Summary – Customer Sentiment Analysis

## Business objective
Classify clothing review text into negative, neutral and positive rating-derived sentiment to support aggregate feedback exploration and prioritization. Use human judgment for individual customer actions.

## Dataset and approach
- Source: [Women's E-Commerce Clothing Reviews](https://www.kaggle.com/datasets/nicapotato/womens-ecommerce-clothing-reviews); data card lists CC0.
- 23,486 raw reviews; 22,634 retained after removing 852 invalid/duplicate rows.
- Fixed stratified train/validation/test: 15,843/3,395/3,396. Text only; rating-derived labels, with ratings excluded from predictors.
- Training-only EDA found a 77.06% positive majority and median length 59 words.
- Final model: class-balanced SGD hinge-loss classifier with unigram/bigram TF-IDF (20,000 features). Selected by validation macro-F1; no test-based selection or post-test refit.

## Independent test evidence
The final model achieved **82.45% accuracy**, **0.6330 macro-F1**, and **63.45% balanced accuracy** on 3,396 independent reviews. The majority-only benchmark achieved 77.06% accuracy and 0.2901 macro-F1; the final model improves macro-F1 by 0.3428. Neutral recall (38.44%) is much lower than positive recall (92.74%), so use the classifier to assist—not replace—human review.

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

## Recommended business actions
1. Use sentiment estimates to organize aggregate feedback and surface potentially negative reviews for human inspection.
2. Route mixed, neutral or ambiguous feedback for review; prioritize class recall and macro-F1 when assessing improvements.
3. Re-evaluate on current, independently annotated and representative data before real-world adoption.
4. Do not present signed decision scores as confidence probabilities or use the model for individual high-stakes decisions.

## Deployment
[Open live Streamlit application](https://sanketh-customer-sentiment-analysis.streamlit.app/)

Day 9 manual verification recorded at 2026-12-17T09:47:38.655795+00:00; six pages, predictions, edge cases and visibility were recorded as checked.

## Limitations and next steps
- **Rating-derived labels:** Not independently annotated customer sentiment or actual emotions. Collect and validate human-labeled examples.
- **Class imbalance and neutral/mixed reviews:** Minority sentiment performance is substantially lower than positive. Use human review for ambiguous feedback; track class-level recall and macro-F1.
- **Domain and temporal shift:** Historical clothing reviews may not represent other products, languages or dates. Evaluate new representative data before broader use.
- **Uncalibrated decision scores:** Scores are not probabilities or reliable confidence percentages. Only introduce calibration using separate appropriate evaluation data.
- **Training–validation gap:** Training macro-F1 exceeds validation macro-F1; generalization limits remain. Regularization, data expansion and leakage-safe future model comparison.
- **Sensitive learned terms or submitted text:** Normalization and pattern screening do not guarantee full de-identification. Review before release; avoid confidential text; restrict or remove if needed.
- **Fairness and external validation:** No formal fairness or external-market validation. Audit errors and subgroup performance on suitable authorized data.
- **Artifact trust and environment changes:** Joblib deserialization executes code; version changes can break compatibility. Use trusted hashes, pinned dependencies and new validation before updates.

Sources: [Day 8 evaluation](day8_final_evaluation.md), [final deployment metadata](../reports/155_final_deployment_metadata.json), [Day 9 record](../reports/179_day9_cloud_deployment.json).
