# Day 8 – Final Model Evaluation and Explainability

Locked model: sgd_hinge_balanced__tfidf_unigram_bigram.
The exact Day 7 train-only model was evaluated on the frozen untouched test set, then copied byte-for-byte for deployment. No refit or retuning was performed.

| Metric | Training | Validation | Independent test |
|---|---:|---:|---:|
| accuracy | 0.9463 | 0.8242 | 0.8245 |
| balanced_accuracy | 0.9218 | 0.6357 | 0.6345 |
| macro_precision | 0.8863 | 0.6285 | 0.6321 |
| macro_recall | 0.9218 | 0.6357 | 0.6345 |
| macro_f1 | 0.9032 | 0.6320 | 0.6330 |
| weighted_f1 | 0.9471 | 0.8255 | 0.8233 |

## Independent test class metrics
| Sentiment | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| negative | 0.5585 | 0.5915 | 0.5746 | 355 |
| neutral | 0.4137 | 0.3844 | 0.3985 | 424 |
| positive | 0.9242 | 0.9274 | 0.9258 | 2617 |

Majority-reference test macro-F1: 0.2901.
Coefficient and additive contribution explanations are associations, not causal explanations. Decision scores are not calibrated probabilities.

See reports/137_final_model_performance.csv, reports/138_final_test_per_class_metrics.csv, and reports/155_final_deployment_metadata.json.
