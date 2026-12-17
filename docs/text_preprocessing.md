# Text Cleaning and Dataset Partitioning

Raw reviews: 23,486
Retained cleaned reviews: 22,634
Removed: 852

## Text normalization
The deterministic normalize_review function in src/text_preprocessing.py performs Unicode normalization, HTML decoding/tag removal, basic email/URL substitution, quote normalization, casefolding and whitespace cleanup. It preserves negation, contractions, numbers, punctuation and emoji. It is not a general privacy scrubber.

## Duplicates
All conflicting identical normalized text groups are excluded. Same-label duplicate bodies retain the lowest original zero-based row ID. Exact normalized duplicate overlaps are zero; paraphrases and near-duplicates are not guaranteed to be detected.

## Data contract
- Predictor: review_text only.
- Target: sentiment (negative, neutral, positive).
- Ratings and structured columns are metadata only, not model predictors.
- Train: 15,843; validation: 3,395; test: 3,396.
- Random seed: 42; stratified 70/15/15 split.
- Test is reserved until independent Day 8 evaluation. No learned transform fitted in Day 2.
- Local files are data/processed/train.parquet, validation.parquet, test.parquet, cleaned_reviews.parquet, split_manifest.parquet and data/interim/review_cleaning_audit.parquet.

Retention and class counts are recorded in reports/19_cleaning_decision_counts.csv and reports/27_split_class_distribution.csv. The processed artifact manifest records SHA-256 hashes.
