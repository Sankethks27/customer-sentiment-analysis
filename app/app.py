"""Customer Sentiment Analysis – six-page Streamlit portfolio application."""
from pathlib import Path
from importlib.metadata import version
import json
import sys
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from src.sentiment_inference import load_sentiment_model, predict_sentiment, MAX_INPUT_CHARS

st.set_page_config(page_title="Customer Sentiment Analysis", page_icon="💬", layout="wide")
PAGES = ["Overview", "Predict sentiment", "Explainability", "Dataset insights", "Model performance", "About"]
LABELS = ["negative", "neutral", "positive"]
EXAMPLES = {
    "Positive-style": "I love this beautiful dress, it fits perfectly!",
    "Mixed-style": "The dress is okay but a little large.",
    "Negative-style": "Not comfortable, poor fabric and disappointing quality.",
}

@st.cache_data
def read_dashboard(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

@st.cache_resource
def get_model(path, fingerprint):
    return load_sentiment_model(path, fingerprint)

try:
    data = read_dashboard(str(ROOT / "app/assets/dashboard.json"))
except (OSError, ValueError):
    st.error("Application data is missing or invalid. Check app/assets/dashboard.json.")
    st.stop()

model_info = data["model"]
test = data["performance"]["test"]
st.sidebar.title("Customer Sentiment Analysis")
st.sidebar.caption("Sanketh · NLP portfolio")
page = st.sidebar.radio("Navigation", PAGES, label_visibility="collapsed", key="page")
st.sidebar.divider()
st.sidebar.caption(f"Model v{model_info['version']} · 3 sentiment classes")
st.sidebar.caption("Rating-derived sentiment estimates; educational demonstration.")

def require_model():
    expected_python = ".".join(data["environment"]["python_version"].split(".")[:2])
    if f"{sys.version_info.major}.{sys.version_info.minor}" != expected_python:
        st.error(f"This model requires Python {expected_python}. Select the matching deployment version.")
        st.stop()
    wrong = [pkg for pkg, v in data["environment"]["versions"].items() if version(pkg) != v]
    if wrong:
        st.error("Model dependency versions differ from the evaluated environment. Check app/requirements.txt.")
        st.stop()
    path = ROOT / model_info["artifact"]
    if not path.is_file():
        st.error("The evaluated model file is not available. Complete the authorized model release step first.")
        st.stop()
    try:
        return get_model(str(path), model_info["sha256"])
    except Exception:
        st.error("The evaluated model could not be verified or loaded. Check the model fingerprint and environment.")
        st.stop()

def render_prediction(result):
    if result["status"] != "ok":
        st.warning(result["message"])
        return
    st.success(f"Predicted sentiment: {result['sentiment'].title()}")
    st.metric("Recognized text features", result["active_features"])
    st.subheader("Decision scores")
    frame = pd.DataFrame({"Sentiment": LABELS, "Decision score": [result["decision_scores"][s] for s in LABELS]})
    st.bar_chart(frame.set_index("Sentiment")["Decision score"])
    st.caption("Signed, uncalibrated model scores. These are not probabilities or confidence percentages.")
    st.subheader("Feature contributions")
    terms = pd.DataFrame(result["top_contributions"])
    if not terms.empty:
        st.bar_chart(terms.set_index("term")["contribution"])
        st.dataframe(terms, hide_index=True)
    st.caption("Contributions describe movement in the predicted class score, not causal explanations. The chart shows only the strongest displayed terms.")

if page == "Overview":
    st.title("Customer sentiment analysis")
    st.write("Explore customer review sentiment with an evaluated three-class text classifier.")
    cols = st.columns(4)
    cols[0].metric("Test accuracy", f"{test['accuracy']:.2%}")
    cols[1].metric("Test macro-F1", f"{test['macro_f1']:.4f}")
    cols[2].metric("Test balanced accuracy", f"{test['balanced_accuracy']:.2%}")
    cols[3].metric("Independent test reviews", f"{data['split']['test']:,}")
    st.subheader("Model")
    st.write(f"{model_info['name']} · {model_info['vectorizer']} · {model_info['feature_count']:,} features")
    st.subheader("Independent test F1 by sentiment")
    per = pd.DataFrame(data["test_per_class"]).set_index("sentiment").reindex(LABELS)
    st.bar_chart(per["f1"])
    st.caption("Navigate to Predict sentiment to try an invented review, or Model performance for complete test metrics.")

elif page == "Predict sentiment":
    st.title("Predict sentiment")
    st.write("Enter a review or choose one of the invented examples.")
    st.caption("Do not enter personal, contact, or confidential information. The hosting service processes inputs; this demo does not intentionally persist them.")
    example = st.selectbox("Example", ["Write your own", *EXAMPLES.keys()], key="example")
    initial = EXAMPLES.get(example, "")
    review = st.text_area("Customer review", value=initial, max_chars=MAX_INPUT_CHARS, height=160, key=f"review_{example}")
    if st.button("Analyze review", type="primary", key="analyze"):
        model = require_model()
        render_prediction(predict_sentiment(model, review, top_n=12))

elif page == "Explainability":
    st.title("Model explainability")
    st.write("The linear classifier adds a class intercept to feature values multiplied by their corresponding weights.")
    st.latex(r"s_c(x)=b_c+\sum_j w_{cj}x_j")
    st.write("Use an invented example to inspect how its recognized terms contribute to the predicted class score.")
    example = st.selectbox("Invented review", list(EXAMPLES.keys()), key="explanation_example")
    st.info(EXAMPLES[example])
    if st.button("Explain example", key="explain"):
        render_prediction(predict_sentiment(require_model(), EXAMPLES[example], top_n=12))
    st.caption("Only terms active in the selected example are shown. We do not expose or download the complete learned vocabulary.")

elif page == "Dataset insights":
    st.title("Dataset insights")
    st.write("Historical women's apparel reviews; sentiment is derived from the original star rating.")
    a,b,c=st.columns(3)
    a.metric("Original reviews", f"{data['dataset']['raw_rows']:,}")
    b.metric("Cleaned reviews", f"{data['dataset']['cleaned_rows']:,}")
    c.metric("Removed", f"{data['dataset']['removed_rows']:,}")
    st.subheader("Frozen partition sizes")
    st.bar_chart(pd.Series(data["split"],name="Reviews"))
    st.subheader("Sentiment counts by partition")
    distribution=pd.DataFrame(data["class_counts"]).T.reindex(["train","validation","test"])[LABELS]
    st.bar_chart(distribution)
    st.dataframe(distribution)
    st.caption("Rating 1–2 → negative; 3 → neutral; 4–5 → positive. Rating is not a model input. No raw dataset is included in this app.")

elif page == "Model performance":
    st.title("Model performance")
    st.write("The final train-only candidate was locked before the first test evaluation; the deployed artifact is an exact copy.")
    a,b,c=st.columns(3)
    a.metric("Test accuracy", f"{test['accuracy']:.2%}")
    b.metric("Test macro-F1", f"{test['macro_f1']:.4f}")
    c.metric("Test balanced accuracy", f"{test['balanced_accuracy']:.2%}")
    st.subheader("Partition performance")
    perf=pd.DataFrame(data["performance"]).T.reindex(["train","validation","test"])
    st.bar_chart(perf[["accuracy","balanced_accuracy","macro_f1"]])
    st.dataframe(perf.round(4))
    st.subheader("Independent test: class metrics")
    per=pd.DataFrame(data["test_per_class"]).set_index("sentiment").reindex(LABELS)
    st.bar_chart(per[["precision","recall","f1"]])
    st.dataframe(per[["precision","recall","f1","support"]].round(4))
    st.subheader("Independent test: confusion matrix")
    cm=pd.DataFrame(data["test_confusion_matrix"],index=[f"Actual {s}" for s in LABELS],columns=[f"Predicted {s}" for s in LABELS])
    st.dataframe(cm)
    st.caption("Rows are actual sentiment, columns are model predictions.")
    st.write(f"Majority-class test macro-F1: {data['majority_reference_test']['macro_f1']:.4f}.")

else:
    st.title("About the project")
    st.write("End-to-end data science portfolio project by Sanketh.")
    st.subheader("Model and deployment")
    st.write(f"Model: {model_info['name']} · Version {model_info['version']}")
    st.write(f"Python {data['environment']['python_version']} (training environment); matching major/minor and model dependency versions required.")
    st.code(model_info["sha256"], language=None)
    st.caption("SHA-256 fingerprint of the evaluated model.")
    st.subheader("Limitations and responsible use")
    for limitation in data["limitations"]:
        st.write("• "+limitation)
    st.write("Use for educational demonstrations and exploratory aggregate feedback analysis, not high-stakes individual decisions.")
    st.markdown("[Project GitHub repository](https://github.com/Sankethks27/customer-sentiment-analysis)")
