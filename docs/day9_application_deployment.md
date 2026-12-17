# Day 9 – Streamlit Application and Cloud Deployment

Six pages: Overview, Predict sentiment, Explainability, Dataset insights, Model performance, About.
Exact evaluated model: sgd_hinge_balanced__tfidf_unigram_bigram; independent test accuracy 0.8245, macro-F1 0.6330.
The inference API rejects empty/overlong text and abstains on all-zero features. Decision scores are not probabilities.

## Local launch
From the project root, activate the original .venv and run:

python -m streamlit run app/app.py

## Authorized release
Review data/deployment_audit/vocabulary_review.csv locally and confirm relevant permissions. Use scripts/prepare_model_release.py. Only publish the exact model after public clearance; otherwise use the authorized restricted bundle/private repository, or keep local.
Do not upload raw or processed reviews, other models, individual test predictions, vocabulary audit, or secrets.

## Streamlit Community Cloud
Choose the appropriate repository, branch main, entrypoint app/app.py, and the recorded Python major/minor. Use app/requirements.txt. Verify all six pages, predictions, guards, fingerprint and visibility in the actual live app.
Run python scripts/record_deployment.py only after successful manual verification. The script records the actual URL; local testing alone does not establish cloud deployment.
