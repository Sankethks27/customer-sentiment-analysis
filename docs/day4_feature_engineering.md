# Day 4 – Text Feature Engineering

Training rows: 15,843; validation rows: 3,395.
Test review contents and labels were not opened. No classification model was trained.

| Representation | Features | Train zero vectors | Validation zero vectors |
|---|---:|---:|---:|
| bow_unigram | 5,652 | 0 | 0 |
| bow_unigram_bigram | 20,000 | 0 | 0 |
| tfidf_unigram | 5,652 | 0 | 0 |
| tfidf_unigram_bigram | 20,000 | 0 | 0 |

All four word representations use training-only vocabulary. TF-IDF learns document weights from training only. Tokenization retains contractions, negation and numbers; min_df=3, max_df=0.98, vocabulary cap=20,000.

Local matrices and vectorizers are referenced in reports/73_day5_feature_handoff.csv. Keep them out of Git. On Day 5 compare classification performance using macro-F1 and per-class metrics; put learned preprocessing inside CV pipelines.
