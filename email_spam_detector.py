import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

# Load dataset
# Ensure your dataset file name is spam.csv
data = pd.read_csv("spam.csv", encoding="latin-1")

# Rename important columns (if dataset has extra columns)
data = data.rename(columns={"v1": "label", "v2": "message"})

# Keep only needed fields
data = data[["label", "message"]]

print("Dataset Loaded Successfully\n")
print(data.head())

# Convert labels to numeric
data["label"] = data["label"].map({"ham": 0, "spam": 1})

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    data["message"], data["label"], test_size=0.2, random_state=42
)

# Convert text to vectors
vectorizer = CountVectorizer()
X_train_cv = vectorizer.fit_transform(X_train)
X_test_cv = vectorizer.transform(X_test)

# Train model
model = MultinomialNB()
model.fit(X_train_cv, y_train)

# Predict for test
y_pred = model.predict(X_test_cv)

print("\nModel accuracy:", round(accuracy_score(y_test, y_pred) * 100, 2), "%")

# Take user input
print("\nEmail Spam Detection")
user_msg = input("Enter an email text message: ")

# Transform and predict
user_msg_cv = vectorizer.transform([user_msg])
prediction = model.predict(user_msg_cv)[0]

if prediction == 1:
    print("\nThis email is: SPAM")
else:
    print("\nThis email is: NOT SPAM")
