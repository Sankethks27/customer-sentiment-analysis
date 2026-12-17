# Day 6 – Advanced Machine Learning Models

Training: 15,843 reviews; validation: 3,395. No test access.
Reproduced 17 prior baseline experiments and trained 24 new sparse linear candidates (LinearSVC, SGD hinge and SGD log loss, with/without balanced class weights).
Ranked all 41 experiments by validation macro-F1; only converged learned candidates were eligible for overall selection.

| Candidate | Experiment | Validation macro-F1 | Accuracy | Balanced accuracy |
|---|---|---:|---:|---:|
| Day 5 winner | multinomial_nb__bow_unigram_bigram | 0.6268 | 0.8009 | 0.6492 |
| Best advanced | sgd_hinge_balanced__tfidf_unigram_bigram | 0.6320 | 0.8242 | 0.6357 |
| Best overall | sgd_hinge_balanced__tfidf_unigram_bigram | 0.6320 | 0.8242 | 0.6357 |

Absolute overall validation macro-F1 gain: +0.0052. Strict improvement: True.

| Sentiment | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| negative | 0.5364 | 0.5590 | 0.5475 | 356 |
| neutral | 0.4163 | 0.4232 | 0.4197 | 423 |
| positive | 0.9329 | 0.9251 | 0.9290 | 2616 |

Validation scores are for comparison, not independent test estimates. No calibrated confidence is claimed. Day 7 tuning uses fresh vectorizers fitted inside training-only stratified CV folds. See reports/110_day7_tuning_shortlist.csv.
