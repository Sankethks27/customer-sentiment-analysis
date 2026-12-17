# Dataset Dictionary – Customer Sentiment Analysis

Source: [Women's E-Commerce Clothing Reviews](https://www.kaggle.com/datasets/nicapotato/womens-ecommerce-clothing-reviews).
Source data card license: CC0. Original CSV remains local.
Loaded rows: 23,486; raw columns: 11.

| Column | Meaning | Modeling role |
| --- | --- | --- |
| Unnamed: 0 | Exported source row identifier | Audit identifier only |
| Clothing ID | Product identifier | Exclude from model |
| Age | Reviewer age in years | Exclude from model; demographic attribute |
| Title | Optional title of review | Exclude from model; use review body consistently |
| Review Text | Free-text customer review body | Only model input after text cleaning |
| Rating | Customer rating on a 1–5 scale | Label source only; never a predictor |
| Recommended IND | Recommendation indicator (0/1) | Exclude; potential target leakage |
| Positive Feedback Count | Number of helpful/positive feedback votes | Exclude; might not be available at inference |
| Division Name | High-level product division | EDA metadata only |
| Department Name | Product department | EDA metadata only |
| Class Name | Product class | EDA metadata only |

The rating is a proxy label, not independent human sentiment annotation.
