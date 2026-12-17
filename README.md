# Customer Sentiment Analysis

<!-- project5-day1 -->
## Project overview
End-to-end NLP classification of rating-derived customer-review sentiment in three classes: negative, neutral and positive.

Dataset: [Women's E-Commerce Clothing Reviews](https://www.kaggle.com/datasets/nicapotato/womens-ecommerce-clothing-reviews).
Original records: 23,486; columns: 11. Model input: review body only.

## Day 1 – Project Setup and Data Understanding
- Recorded the actual environment and source fingerprint.
- Audited the 10 documented data fields and optional source index.
- Defined rating-derived labels; no model trained.
- Identified 845 missing/blank review bodies for Day 2.
- Prepared 16 reports and five audit charts.
- Planned stratified train/validation/test partitioning before learning any text vocabulary.

See [dataset dictionary](docs/data_dictionary.md) and [project plan](docs/project_plan.md).
Raw review text and trained artifacts remain local.
<!-- /project5-day1 -->

<!-- project5-day2 -->
## Day 2 – Text Cleaning and Preprocessing
- Preserved the raw dataset and verified its Day 1 fingerprint.
- Created shared deterministic text normalization.
- Retained 22,634 unique, consistent labeled reviews from 23,486 source rows.
- Fixed stratified train/validation/test partitions: 15,843 / 3,395 / 3,396.
- Verified no shared review IDs or exact normalized text hashes between partitions.
- Exported 18 aggregate reports, six charts and local Parquet artifacts.
- Next: training-only EDA. No vectorizer or model trained.

[Text preprocessing guide](docs/text_preprocessing.md)
<!-- /project5-day2 -->

<!-- project5-day3 -->
## Day 3 – Exploratory Data Analysis
- Inspected 15,843 training reviews only; validation and held-out test contents were not loaded.
- Identified positive as majority class (77.06%); median review length 59.0 words.
- Analyzed word and bigram document prevalence, class-distinctive terms, lexical cues and aggregate product metadata.
- Exported 24 reports and 12 visualizations. No learned vocabulary or model fitted.
- [Training-only EDA findings](docs/day3_eda_findings.md)
<!-- /project5-day3 -->

<!-- project5-day4 -->
## Day 4 – Text Feature Engineering
- Four sparse Bag of Words/TF-IDF candidates; vectorizers fitted on training only.
- Transformed validation without fitting; test remains reserved.
- Feature dimensions: bow_unigram: 5,652, bow_unigram_bigram: 20,000, tfidf_unigram: 5,652, tfidf_unigram_bigram: 20,000.
- Generated 18 reports, 6 charts and local reusable artifacts.
- [Feature engineering documentation](docs/day4_feature_engineering.md)
<!-- /project5-day4 -->

<!-- project5-day5 -->
## Day 5 – Baseline Classification Models
- Compared 17 experiments (16 learned baselines and one dummy benchmark) on the fixed validation split.
- Best eligible learned baseline: `multinomial_nb__bow_unigram_bigram`; validation macro-F1 0.6268, accuracy 0.8009.
- Majority benchmark validation macro-F1: 0.2901; beats dummy: True.
- Test set remains reserved.
- [Baseline modeling results](docs/day5_baseline_models.md)
<!-- /project5-day5 -->
