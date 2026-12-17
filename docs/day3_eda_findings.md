# Day 3 – Exploratory Data Analysis (Training Only)

Training records: 15,843.
Class distribution: negative 1,658, neutral 1,976, positive 12,209.
Majority class: positive (77.06%); majority/minority ratio: 7.36.
Median review length: 59.0 whitespace-delimited words.
Exploratory distinct word tokens: 11,894.
Frequent training words (minimum document support 20): love, not, size, fit, dress.
Frequent training bigrams: i love, this dress, a little, i ordered, love the.

The label is derived from the product rating, not independently annotated sentiment. Association with recommendation is descriptive and must not be used as an input. Product and age metadata are audit/EDA fields only. Term prevalence does not establish causal drivers of customer sentiment.

## Day 4 plan
Compare sparse Bag of Words and TF-IDF, preserve negation, evaluate unigrams/bigrams and audit all-zero vectors. Fit the vocabulary/IDF on training data only, and refit inside training folds during later tuning. Use macro-F1, balanced accuracy and per-class metrics for imbalanced classification. Validation and test review contents were not loaded for Day 3.
