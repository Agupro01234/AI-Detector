import csv
import os
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


DATA_FILE = "essays.csv"
MODEL_FILE = "essay_model.pkl"


def train_model():
    texts = []
    labels = []

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            texts.append(row["text"])
            labels.append(row["label"].strip().lower())

    if len(set(labels)) < 2:
        raise ValueError("The dataset needs both human and ai examples.")

    model = Pipeline([
        ("tfidf", TfidfVectorizer(
            lowercase=True,
            ngram_range=(1, 2),
            sublinear_tf=True
        )),
        ("classifier", LogisticRegression(
            max_iter=1000,
            class_weight="balanced"
        ))
    ])

    model.fit(texts, labels)
    joblib.dump(model, MODEL_FILE)

    return model


def analyze_essay(text):
    if not os.path.exists(MODEL_FILE):
        model = train_model()
    else:
        model = joblib.load(MODEL_FILE)

    probabilities = model.predict_proba([text])[0]
    classes = model.classes_

    results = dict(zip(classes, probabilities))

    ai_probability = float(results.get("ai", 0))
    human_probability = float(results.get("human", 0))

    return {
        "ai": round(ai_probability * 100, 2),
        "human": round(human_probability * 100, 2)
    }
