import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

data = {
    "url": [
        "https://google.com",
        "https://github.com",
        "http://free-money-now.ru",
        "http://secure-paypal-login-alert.com",
        "https://amazon.in",
        "http://bank-verification-update.net"
    ],
    "label": [0, 0, 1, 1, 0, 1]
}

df = pd.DataFrame(data)

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df["url"])
y = df["label"]

model = LogisticRegression()
model.fit(X, y)

pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))
