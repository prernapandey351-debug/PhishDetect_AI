PhishDetect AI

AI-Based Phishing URL Detection System

PhishDetect AI is a machine learning-based web application designed to identify potentially phishing URLs and distinguish them from legitimate URLs.

The project uses a Random Forest classification model and URL-based feature extraction to analyze submitted URLs and predict whether they are Phishing or Legitimate.

Live Demo

"Open PhishDetect AI" (https://phishdetect-ai-d722.onrender.com)

Project Overview

Phishing attacks use deceptive websites and URLs to trick users into sharing sensitive information. PhishDetect AI aims to help users identify suspicious URLs through machine learning-based analysis.

Users can enter a URL into the web application and receive a prediction.

Key Features

- Phishing and legitimate URL classification
- Machine learning-based prediction using Random Forest
- URL feature extraction
- Prediction confidence display
- Web-based interface built with Flask
- Model trained using Scikit-learn

Technology Stack

- Programming Language: Python
- Machine Learning: Scikit-learn
- Data Processing: Pandas, NumPy
- Web Framework: Flask
- Model Storage: Joblib
- Frontend: HTML, CSS

Machine Learning Approach

The system extracts URL-based features and uses a trained Random Forest classifier to predict the URL category.

Some extracted features include:

- URL length
- Hostname length
- Path length
- Number of dots and hyphens
- Number of digits
- Presence of an IP address
- Subdomain count
- Suspicious keyword count
- HTTPS-related indicators

Run the Project Locally

1. Clone the repository

git clone https://github.com/prernapandey351-debug/PhishDetect_AI.git

2. Open the project folder

cd PhishDetect_AI

3. Install dependencies

pip install -r requirements.txt

4. Run the application

python app.py

Open the local address displayed in your terminal to access the application.

Project Structure

PhishDetect_AI/
├── data/
├── templates/
├── app.py
├── app_backup.py
├── download_dataset.py
├── features.py
├── predict_url.py
├── train_model.py
├── requirements.txt
└── README.md

Project Purpose

This project was developed as an academic project to explore the application of machine learning in cybersecurity, particularly phishing URL detection.

Author

Prerna Pandey

B.Tech – Artificial Intelligence and Machine Learning

GitHub: "prernapandey351-debug" (https://github.com/prernapandey351-debug)

---

Note: This project is an academic detection tool. Its predictions are not a guarantee that a website is safe or malicious. Always verify suspicious links before opening them 
