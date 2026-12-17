"""Inference utilities for the evaluated three-class sentiment pipeline.

Decision scores and additive contributions are not probabilities.
Only load your own trusted, hash-verified joblib artifacts.
"""
from pathlib import Path
import hashlib
import numpy as np
import joblib
from .text_preprocessing import normalize_review

LABELS = {0: "negative", 1: "neutral", 2: "positive"}
MAX_INPUT_CHARS = 5000

def load_sentiment_model(path, expected_sha256):
    """Load a trusted artifact only after checking its exact SHA-256."""
    p = Path(path)
    h = hashlib.sha256()
    with p.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    if h.hexdigest() != expected_sha256:
        raise ValueError("Sentiment model fingerprint mismatch.")
    model = joblib.load(p)
    if list(model.named_steps) != ["vectorizer", "classifier"]:
        raise ValueError("Unexpected pipeline layout.")
    if list(model.named_steps["classifier"].classes_) != [0, 1, 2]:
        raise ValueError("Unexpected sentiment label order.")
    return model

def predict_sentiment(model, raw_text, top_n=10):
    """Normalize raw review and return label, uncalibrated margins and contributions."""
    if not isinstance(raw_text, str):
        return {"status": "invalid_input", "sentiment": None, "message": "Enter review text."}
    if len(raw_text) > MAX_INPUT_CHARS:
        return {"status": "too_long", "sentiment": None, "message": f"Use at most {MAX_INPUT_CHARS} characters."}
    text = normalize_review(raw_text)
    if not text:
        return {"status": "empty_input", "sentiment": None, "message": "Enter a review with meaningful text."}
    vectorizer = model.named_steps["vectorizer"]
    classifier = model.named_steps["classifier"]
    X = vectorizer.transform([text]).tocsr()
    if X.nnz == 0:
        return {"status": "no_known_features", "sentiment": None, "message": "No recognized text features; please provide a more detailed review."}
    pred = int(classifier.predict(X)[0])
    classes = np.asarray(classifier.classes_)
    decision = np.asarray(classifier.decision_function(X))[0]
    c = int(np.where(classes == pred)[0][0])
    coefficients = np.asarray(classifier.coef_)[c]
    names = vectorizer.get_feature_names_out()
    active = X.indices
    values = X.data
    contrib = values * coefficients[active]
    order = sorted(range(len(active)), key=lambda i: (-abs(float(contrib[i])), str(names[active[i]])))[:max(0,int(top_n))]
    explanation = [{"term": str(names[active[j]]), "feature_value": float(values[j]),
                    "coefficient": float(coefficients[active[j]]), "contribution": float(contrib[j])} for j in order]
    return {"status": "ok", "sentiment": LABELS[pred], "encoded_label": pred,
            "decision_scores": {LABELS[int(k)]: float(v) for k, v in zip(classes, decision)},
            "score_type": "uncalibrated_decision_score", "probability_calibrated": False,
            "active_features": int(X.nnz), "intercept": float(classifier.intercept_[c]),
            "all_feature_contributions_sum": float(contrib.sum()),
            "top_contributions": explanation}
