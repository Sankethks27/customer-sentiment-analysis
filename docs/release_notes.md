# Customer Sentiment Analysis v1.0.0

## Release highlights
- End-to-end three-class NLP classification with 22,634 cleaned reviews.
- Leakage-aware stratified splitting, training-only text feature extraction, baseline/advanced model comparison and cross-validation.
- Final `sgd_hinge_balanced__tfidf_unigram_bigram` evaluated on 3,396 independent reviews without post-test refit.
- Independent test accuracy 82.45%, macro-F1 0.6330, balanced accuracy 63.45%.
- Six-page Streamlit app with signed decision scores, additive explanations and input safeguards.
- Published aggregate reporting, final documentation and reproducibility checks.

[Open live Streamlit application](https://sanketh-customer-sentiment-analysis.streamlit.app/)

Model SHA-256: `bfac7274bdcd8945f66f4d8595f16b3e5c79530be63b03a033912c0639d86c8b`. See [model card](model_card.md) for caveats; educational portfolio release, not a production-certified system. Do not attach raw data or unapproved artifacts to a GitHub release.
