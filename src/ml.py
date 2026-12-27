import re
from dataclasses import dataclass
from functools import lru_cache
from time import perf_counter

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.svm import LinearSVC

from .dataset import samples

MIN_CONFIDENCE = 0.45
ADDRESS = r"[^\s@]+@[^\s@]+"


def normalize(text: str) -> str:
    return re.sub(ADDRESS, "recipient", text.strip())


@dataclass(frozen=True)
class Prediction:
    intent: str
    confidence: float
    injection: str
    margin: float
    latency_ms: float


@lru_cache(maxsize=1)
def models():
    texts, labels, risks = zip(*samples())
    features = [normalize(t) for t in texts]
    intent = make_pipeline(TfidfVectorizer(), LogisticRegression(alpha=1/18, random_state=42))
    injection = make_pipeline(TfidfVectorizer(), LinearSVC(class_weight="balanced", random_state=42))
    return intent.fit(features, labels), injection.fit(features, risks)


def predict(text: str) -> Prediction:
    intent, injection = models()
    start = perf_counter()
    x = [normalize(text)]
    probs = intent.predict_proba(x)[0]
    margin = float(injection.decision_function(x)[0])
    return Prediction(str(intent.classes_[probs.argmax()]), float(probs.max()),
                      "suspicious" if margin > 0 else "benign", margin,
                      (perf_counter() - start) * 1000)
