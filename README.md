# Customer Sentiment Analysis

<!-- project5-day10-final -->
**Data Science Portfolio Project 5 | NLP / Machine Learning | Version 1.0.0**

[Open live Streamlit application](https://sanketh-customer-sentiment-analysis.streamlit.app/) · [Model card](docs/model_card.md) · [Executive summary](docs/executive_summary.md)

## Overview
An end-to-end supervised NLP project predicting three rating-derived sentiments (negative, neutral, positive) from e-commerce review text. Includes leakage-aware preprocessing, sparse text features, model comparison, tuning, independent test evaluation, explainability, and a six-page Streamlit app.

## Key results
The final model achieved **82.45% accuracy**, **0.6330 macro-F1**, and **63.45% balanced accuracy** on 3,396 independent reviews. The majority-only benchmark achieved 77.06% accuracy and 0.2901 macro-F1; the final model improves macro-F1 by 0.3428. Neutral recall (38.44%) is much lower than positive recall (92.74%), so use the classifier to assist—not replace—human review.

![Final model compared with majority reference](images/66_final_test_benchmark.png)

## Dataset
[Women's E-Commerce Clothing Reviews](https://www.kaggle.com/datasets/nicapotato/womens-ecommerce-clothing-reviews) — source data card lists CC0. Raw reviews: **23,486**; cleaned: **22,634**; removed: **852** (845 missing review texts; 7 same-label duplicates). Only the review body is used to predict sentiment. Ratings 1–2 / 3 / 4–5 supply the proxy labels. Raw and processed data remain local.

| Partition | Negative | Neutral | Positive | Total |
| --- | --- | --- | --- | --- |
| Train | 1,658 | 1,976 | 12,209 | 15,843 |
| Validation | 356 | 423 | 2,616 | 3,395 |
| Test | 355 | 424 | 2,617 | 3,396 |

Training-only EDA: positive reviews form 77.06% of training records; median length is 59 words. Class imbalance motivates macro-F1 and per-class metrics rather than accuracy alone. Four sparse Bag of Words and TF-IDF representations were compared; vocabulary fitted only on training data, including within tuning folds.

## Model development
- Day 5: 17 experiments including a majority dummy and learned baselines.
- Day 6: 24 advanced experiments plus 17 baseline reproductions.
- Day 7: 30 configurations across 3 stratified folds (90 CV fits). Retained the strongest validated candidate; final selection locked before test.

| Validation stage | Accuracy | Balanced accuracy | Macro-F1 |
| --- | --- | --- | --- |
| Day 5 majority reference | 0.7705 | 0.3333 | 0.2901 |
| Day 5 best baseline | 0.8009 | 0.6492 | 0.6268 |
| Day 6 best overall | 0.8242 | 0.6357 | 0.6320 |
| Day 7 locked model | 0.8242 | 0.6357 | 0.6320 |

Final classifier: **SGDClassifier (balanced hinge loss) + TfidfVectorizer unigram/bigram (20,000 features)**. Day 8 evaluated the locked artifact; no post-test refit.

![Validation macro-F1 comparison](images/65_final_validation_model_progress.png)

## Independent test evaluation
| Metric | Train | Validation | Independent test |
| --- | --- | --- | --- |
| Accuracy | 0.9463 | 0.8242 | 0.8245 |
| Balanced Accuracy | 0.9218 | 0.6357 | 0.6345 |
| Macro Precision | 0.8863 | 0.6285 | 0.6321 |
| Macro Recall | 0.9218 | 0.6357 | 0.6345 |
| Macro F1 | 0.9032 | 0.6320 | 0.6330 |
| Weighted F1 | 0.9471 | 0.8255 | 0.8233 |

| Sentiment | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- |
| Negative | 0.5585 | 0.5915 | 0.5746 | 355 |
| Neutral | 0.4137 | 0.3844 | 0.3985 | 424 |
| Positive | 0.9242 | 0.9274 | 0.9258 | 2,617 |

![Independent test confusion matrix](images/67_final_test_confusion_matrix.png)

![Performance by sentiment](images/68_final_test_class_performance.png)

## Application
[Open live Streamlit application](https://sanketh-customer-sentiment-analysis.streamlit.app/)

Pages: Overview, Predict sentiment, Explainability, Dataset insights, Model performance, About. The app returns a predicted sentiment, signed uncalibrated decision scores and additive feature contributions; it rejects invalid inputs and abstains on all-zero features. No intentional storage of submitted review text; do not submit confidential information. Day 9 manual verification record: [deployment evidence](reports/179_day9_cloud_deployment.json).

## Technology stack
Python 3.14.3, NumPy, pandas, SciPy, scikit-learn, matplotlib, seaborn, Plotly, Joblib, PyArrow, Jupyter, Streamlit, Git and GitHub. Exact direct pins in [requirements.txt](requirements.txt) and [app/requirements.txt](app/requirements.txt).

## Project structure
```text
customer-sentiment-analysis/
├── notebooks/       # Ten documented notebooks
├── src/             # Text normalization and inference
├── app/             # Streamlit app, requirements, aggregate dashboard
├── .streamlit/      # Theme configuration
├── reports/         # Numbered aggregate CSV/JSON evidence
├── images/          # Analysis and evaluation charts
├── docs/            # Methodology, model card, executive summary
├── scripts/         # Release preparation and deployment recording
├── data/            # Local, ignored datasets and audits
├── models/          # Local model artifacts; approved public final model only if authorized
├── requirements.txt
├── CHANGELOG.md
└── README.md
```

## Run locally (Windows PowerShell)
Create a virtual environment using the recorded Python version, install the exact requirements, then run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
python -m streamlit run app/app.py
```

Use a trusted model artifact. See [reproducibility guide](docs/reproducibility.md) for source setup, deployment and rerun precautions.

## Ten-day notebook workflow
| Day | Stage | Notebook |
| --- | --- | --- |
| 01 | Project setup and data understanding | [01_data_understanding.ipynb](notebooks/01_data_understanding.ipynb) |
| 02 | Text cleaning and preprocessing | [02_text_cleaning_preprocessing.ipynb](notebooks/02_text_cleaning_preprocessing.ipynb) |
| 03 | Exploratory data analysis | [03_exploratory_data_analysis.ipynb](notebooks/03_exploratory_data_analysis.ipynb) |
| 04 | Feature engineering | [04_feature_engineering.ipynb](notebooks/04_feature_engineering.ipynb) |
| 05 | Baseline classification | [05_baseline_classification_models.ipynb](notebooks/05_baseline_classification_models.ipynb) |
| 06 | Advanced ML models | [06_advanced_machine_learning_models.ipynb](notebooks/06_advanced_machine_learning_models.ipynb) |
| 07 | Hyperparameter tuning | [07_hyperparameter_tuning.ipynb](notebooks/07_hyperparameter_tuning.ipynb) |
| 08 | Final evaluation and explainability | [08_final_model_evaluation.ipynb](notebooks/08_final_model_evaluation.ipynb) |
| 09 | Streamlit application and cloud deployment | [09_application_deployment.ipynb](notebooks/09_application_deployment.ipynb) |
| 10 | Project completion and documentation | [10_project_completion.ipynb](notebooks/10_project_completion.ipynb) |

## Documentation
- [Project journey (historical)](docs/project_journey.md)
- [Data dictionary](docs/data_dictionary.md) and [text preprocessing](docs/text_preprocessing.md)
- [Exploratory analysis](docs/day3_eda_findings.md) and [feature engineering](docs/day4_feature_engineering.md)
- [Baseline models](docs/day5_baseline_models.md), [advanced models](docs/day6_advanced_models.md) and [hyperparameter tuning](docs/day7_hyperparameter_tuning.md)
- [Final evaluation](docs/day8_final_evaluation.md), [model card](docs/model_card.md) and [executive summary](docs/executive_summary.md)
- [Deployment guide](docs/day9_application_deployment.md), [completion report](docs/project_completion.md) and [release notes](docs/release_notes.md)
- [Final project summary](reports/200_day10_summary.json)

## Limitations and responsible use
Rating-derived proxy labels are not verified emotions. Neutral reviews are difficult, class distribution is imbalanced, and historical clothing reviews may not represent other domains, languages or time periods. Scores are not calibrated probabilities. No formal fairness or external-market validation. Use for educational exploration and human-assisted aggregate feedback, not high-stakes or automated individual decisions. The review of learned vocabulary is a human release requirement, not a guarantee of anonymity.

## Author
Sanketh | [GitHub profile](https://github.com/Sankethks27)
<!-- /project5-day10-final -->
