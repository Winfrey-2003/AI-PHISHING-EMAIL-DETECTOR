import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report


# Load dataset
df = pd.read_csv("datasets/mydata.csv")

# Features and labels
X = df["text"]
y = df["label"]

# Convert text into numbers
vectorizer = TfidfVectorizer(
    max_features=5000,
    stop_words="english"
)

X = vectorizer.fit_transform(X)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model = LogisticRegression(max_iter=1000)

model.fit(X_train, y_train)

# Evaluate
predictions = model.predict(X_test)

print(classification_report(y_test, predictions))

# Save model
joblib.dump(
    model,
    "models/phishing_text_model.pkl"
)

joblib.dump(
    vectorizer,
    "models/tfidf.pkl"
)

print("Training complete.")