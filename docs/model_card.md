# Model Card – Customer Sentiment Analysis

<!-- project5-day8 -->
## Model details
- Model: sgd_hinge_balanced__tfidf_unigram_bigram (SGDClassifier). Version 1.0.0.
- Feature extraction: TfidfVectorizer, n-grams [1, 2], 20,000 features.
- Task: three-class rating-proxy customer sentiment. Input: review text only; labels negative, neutral, positive.
- Training 15,843; validation 3,395; independent test 3,396.
- No post-test refit; deployment artifact is identical to the evaluated model.

## Intended and out-of-scope use
Educational demo, aggregate customer feedback triage and exploration. Not an independently validated measure of actual emotions or a basis for high-stakes individual decisions.

## Evaluation
| Metric | Training | Validation | Independent test |
|---|---:|---:|---:|
| accuracy | 0.9463 | 0.8242 | 0.8245 |
| balanced_accuracy | 0.9218 | 0.6357 | 0.6345 |
| macro_precision | 0.8863 | 0.6285 | 0.6321 |
| macro_recall | 0.9218 | 0.6357 | 0.6345 |
| macro_f1 | 0.9032 | 0.6320 | 0.6330 |
| weighted_f1 | 0.9471 | 0.8255 | 0.8233 |

| Sentiment | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| negative | 0.5585 | 0.5915 | 0.5746 | 355 |
| neutral | 0.4137 | 0.3844 | 0.3985 | 424 |
| positive | 0.9242 | 0.9274 | 0.9258 | 2617 |

## Explainability and limitations
Class coefficient weights and local additive contributions. Decision scores are not probabilities or calibrated confidence.
- Rating-derived proxy labels, not independently annotated emotions
- Historical women's apparel reviews; domain and temporal shift
- Neutral and mixed sentiment can be hard to distinguish
- Model decision scores are not calibrated probabilities
- No formal fairness or external-market evaluation
- Rare vocabulary terms may contain personal information; review before public distribution

## Deployment
- Artifact: models/final/final_sentiment_pipeline.joblib. Metadata: reports/155_final_deployment_metadata.json.
- Streamlit application planned for Day 9. Empty and all-zero-feature input is rejected/abstained. No live application claim yet.
<!-- /project5-day8 -->
