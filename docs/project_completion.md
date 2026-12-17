# Project Completion – Customer Sentiment Analysis v1.0.0

## Scope
Ten-day end-to-end portfolio workflow. Days 1–9 are marked completed in their recorded summary reports; Day 10 reconciles earlier evidence, validates the existing release, generates final artifacts and prepares documentation for Git publication.

## Results
The final model achieved **82.45% accuracy**, **0.6330 macro-F1**, and **63.45% balanced accuracy** on 3,396 independent reviews. The majority-only benchmark achieved 77.06% accuracy and 0.2901 macro-F1; the final model improves macro-F1 by 0.3428. Neutral recall (38.44%) is much lower than positive recall (92.74%), so use the classifier to assist—not replace—human review.

| Metric | Train | Validation | Independent test |
| --- | --- | --- | --- |
| Accuracy | 0.9463 | 0.8242 | 0.8245 |
| Balanced Accuracy | 0.9218 | 0.6357 | 0.6345 |
| Macro Precision | 0.8863 | 0.6285 | 0.6321 |
| Macro Recall | 0.9218 | 0.6357 | 0.6345 |
| Macro F1 | 0.9032 | 0.6320 | 0.6330 |
| Weighted F1 | 0.9471 | 0.8255 | 0.8233 |

## Evidence
- [Final integrity audit](../reports/189_release_integrity_audit.csv)
- [Environment validation](../reports/190_environment_validation.csv)
- [Notebook inventory](../reports/191_notebook_inventory.csv)
- [Day 9 cloud verification](../reports/179_day9_cloud_deployment.json)
- [Final validation](../reports/199_day10_validation_report.csv)
- [Final project summary](../reports/200_day10_summary.json)

## Remaining manual steps
Review all outputs and sensitive-content boundaries, commit and push Day 10 changes, publish a v1.0.0 GitHub release, and verify links. These publication actions are not performed by this notebook. The deployment record is manual evidence, not a fresh independent cloud health check.
