# AI Malicious URL Scanner (Advanced Version)

## Project Description

AI Malicious URL Scanner is an advanced cybersecurity application that detects whether a given URL is safe or potentially malicious.

This system combines:

- Machine Learning based phishing detection
- Suspicious keyword analysis
- HTTPS validation
- Risk score calculation

The application provides a final risk level (Safe, Medium Risk, High Risk) based on both ML prediction and security heuristics.

---

## Key Features

- Machine Learning based URL classification
- Risk score calculation (0–100)
- Suspicious keyword detection
- HTTPS verification
- Numeric pattern detection
- Clean Flask web interface

---

## Tech Stack

- Python
- Flask
- Scikit-learn
- Pandas
- HTML / CSS

---

## Project Structure

AI-Malicious-URL-Scanner-Advanced-Version/

- train.py
- app.py
- model.pkl
- vectorizer.pkl
- requirements.txt
- templates/
  - index.html

---

## How It Works

1. The model is trained using labeled URLs.
2. User enters a URL.
3. The system:
   - Runs ML prediction
   - Checks suspicious keywords (login, verify, bank, alert, free, etc.)
   - Checks HTTPS usage
   - Detects numeric patterns
4. Calculates overall risk score.
5. Displays:
   - SAFE
   - MEDIUM RISK
   - HIGH RISK

---

## How to Run

1. Install dependencies:

pip install -r requirements.txt

2. Train the model:

python train.py

3. Run the application:

python app.py

4. Open in browser:

http://127.0.0.1:5000

---

## Example

Input:
http://secure-bank-login-alert.com

Output:
HIGH RISK ⚠️
Risk Score: 80/100

Input:
https://github.com

Output:
SAFE ✅
Risk Score: 10/100

---

## Future Improvements

- WHOIS domain age lookup
- IP reputation check
- VirusTotal API integration
- REST API version
- Cloud deployment
- Advanced UI dashboard

---

## Author

Rakesh V  
Computer Science Student  
Interested in AI, Cybersecurity & Data Science
