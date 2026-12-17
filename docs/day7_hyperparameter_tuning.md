# Day 7 – Hyperparameter Tuning

Training: 15,843; external validation: 3,395; test unopened.
Executed 30 grid configurations × 3 stratified training folds = 90 CV fits.
Refitted 5 eligible CV winners on full training text; compared these with the original Day 6 winner.
Selected candidate: **day6_reference** (sgd_hinge_balanced__tfidf_unigram_bigram).
Selected parameter overrides: {}.
Day 6 validation macro-F1: 0.6320; selected validation macro-F1: 0.6320; absolute gain: +0.0000.
Selected accuracy: 0.8242; balanced accuracy: 0.6357.

| Sentiment | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| negative | 0.5364 | 0.5590 | 0.5475 | 356 |
| neutral | 0.4163 | 0.4232 | 0.4197 | 423 |
| positive | 0.9329 | 0.9251 | 0.9290 | 2616 |

Validation results guided selection and are not independent test results. The selected train-only pipeline is locked for Day 8; do not change the model based on test outcomes. No calibrated confidence or final deployment refit is claimed.
