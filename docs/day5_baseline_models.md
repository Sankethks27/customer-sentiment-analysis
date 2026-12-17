# Day 5 – Baseline Classification Models

Training: 15,843 reviews; validation: 3,395 reviews. Reserved test not accessed.
Compared one majority dummy plus 16 learned baselines. Ranking used validation macro-F1; candidates with unresolved convergence warnings were excluded from winner selection.

Dummy validation macro-F1: 0.2901.
Best eligible learned experiment: **multinomial_nb__bow_unigram_bigram**.
Best validation macro-F1: 0.6268; accuracy: 0.8009; balanced accuracy: 0.6492.
Beats majority dummy on macro-F1: True.

| Sentiment | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| negative | 0.5318 | 0.5169 | 0.5242 | 356 |
| neutral | 0.3681 | 0.5508 | 0.4413 | 423 |
| positive | 0.9528 | 0.8800 | 0.9149 | 2616 |

These are provisional validation results, not final test estimates. See reports/81_baseline_model_leaderboard.csv and reports/91_day6_modeling_handoff.csv. Day 6 compares stronger sparse-compatible classifiers; fit preprocessing inside training CV folds during tuning. Labels are rating-derived proxies; no calibrated confidence or external-market evaluation is claimed.
