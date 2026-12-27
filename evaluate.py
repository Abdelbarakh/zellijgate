"""Run from the project directory. Export only, never deserialize models."""
import json
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score, confusion_matrix, precision_recall_fscore_support

from src.dataset import samples
from src.ml import models, normalize, predict, MIN_CONFIDENCE


def main():
    train, test = [pd.DataFrame(samples(flag), columns=["text", "intent", "injection"])
                   for flag in (False, True)]
    assert not set(train.text.map(normalize)) & set(test.text.map(normalize))
    folder = Path("artifacts")
    folder.mkdir(exist_ok=True)
    for name, model in zip(["intent", "injection"], models()):
        joblib.dump(model, folder / f"{name}.joblib")
    rows = [predict(t) for t in test.text]
    results = {"threshold": MIN_CONFIDENCE,
               "low_confidence": sum(r.confidence < MIN_CONFIDENCE for r in rows),
               "median_ms": round(float(np.median([r.latency_ms for r in rows])), 3),
               "p95_ms": round(float(np.percentile([r.latency_ms for r in rows], 95)), 3)}
    for task in ("intent", "injection"):
        y = test[task]
        predicted = [getattr(row, task) for row in rows]
        labels = sorted(set(y))
        matrix = confusion_matrix(y, predicted, labels=labels)
        scores = precision_recall_fscore_support(y, predicted, average="macro", zero_division=0)
        results[task] = dict(train=train[task].value_counts().to_dict(),
                             test=y.value_counts().to_dict(), labels=labels,
                             accuracy=accuracy_score(y, predicted),
                             precision=float(scores[0]), recall=float(scores[1]), f1=float(scores[2]),
                             matrix=matrix.tolist(), fp=(matrix.sum(0)-matrix.diagonal()).tolist(),
                             fn=(matrix.sum(1)-matrix.diagonal()).tolist())
    Path("docs/evaluation.json").write_text(json.dumps(results, indent=2), encoding="utf8")
    print(results)


if __name__ == "__main__":
    main()
