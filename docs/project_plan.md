# Project 5 – Customer Sentiment Analysis

## Goal
Learn to classify user-provided apparel review text as negative, neutral or positive using rating-derived labels.

## Label policy
1–2 stars = negative, 3 stars = neutral, 4–5 stars = positive.
Use only Review Text as the model input. Exclude rating, recommendation, demographic and product metadata.

## Leakage prevention
On Day 2 discard missing/blank text, deterministically normalize reviews, exclude conflicting identical texts and deduplicate same-label text groups before the split. Use stratified 70/15/15 train/validation/test splits with seed 42. Fit text vocabulary, TF-IDF weights and learned preprocessing only on training or the relevant training folds. Use validation for selection and retain test for Day 8. No customer ID or timestamps are available for a customer-group or temporal split.

## Evaluation
Primary metric: macro-F1; also accuracy, balanced accuracy, per-class precision, recall and F1, confusion matrix. Compare majority and text baselines. Explain label noise and domain limitations.

## Roadmap
1. Setup and data understanding
2. Text cleaning and leakage-safe partitioning
3. Development-only exploratory analysis
4. Bag of Words and TF-IDF
5. Baseline sentiment classification
6. Machine learning comparison
7. Hyperparameter tuning
8. Independent evaluation and final model
9. Streamlit application and deployment
10. Project audit and portfolio documentation
