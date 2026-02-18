from flask import Flask, render_template, request
import pickle
import re

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

def additional_checks(url):
    risk = 0

    if not url.startswith("https"):
        risk += 20

    suspicious_keywords = ["login", "verify", "update", "bank", "free", "alert"]
    for word in suspicious_keywords:
        if word in url.lower():
            risk += 10

    if re.search(r'\d', url):
        risk += 10

    return risk

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    risk_score = 0

    if request.method == "POST":
        url = request.form["url"]

        transformed = vectorizer.transform([url])
        prediction = model.predict(transformed)[0]

        risk_score = additional_checks(url)

        if prediction == 1:
            risk_score += 40

        if risk_score > 70:
            result = "HIGH RISK ⚠️"
        elif risk_score > 40:
            result = "MEDIUM RISK ⚠️"
        else:
            result = "SAFE ✅"

    return render_template("index.html", result=result, risk=risk_score)

if __name__ == "__main__":
    app.run(debug=True)
