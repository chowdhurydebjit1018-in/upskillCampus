# 🚀 PredictX AI
### Explainable Industrial Predictive Maintenance Platform

> **Predict equipment failures before they happen using Machine Learning, Explainable AI, and Intelligent Maintenance Recommendations.**

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange?style=for-the-badge&logo=scikitlearn)
![XGBoost](https://img.shields.io/badge/XGBoost-Gradient%20Boosting-green?style=for-the-badge)
![SHAP](https://img.shields.io/badge/Explainable%20AI-SHAP-red?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-ff4b4b?style=for-the-badge&logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-success?style=for-the-badge)

---

## 📌 Overview

**PredictX AI** is an end-to-end **Industrial Predictive Maintenance Platform** designed to predict machine failures before they occur using Machine Learning. The platform analyzes industrial sensor data, estimates failure probability, calculates machine health scores, classifies operational risk, explains predictions using Explainable AI (SHAP), and provides intelligent maintenance recommendations through an interactive dashboard.

This project demonstrates the complete Machine Learning lifecycle, from data preprocessing and exploratory analysis to model deployment and explainable AI, making it suitable for Industry 4.0 applications.

---

## 🎯 Problem Statement

Unexpected equipment failures are among the leading causes of production downtime in manufacturing industries.

Traditional maintenance strategies are:

- Reactive (after failure)
- Preventive (time-based)
- Expensive
- Inefficient

These approaches often lead to:

- Production losses
- Increased maintenance costs
- Equipment damage
- Reduced operational efficiency
- Safety risks

PredictX AI addresses these challenges by enabling predictive maintenance using Artificial Intelligence.

---

## 💡 Proposed Solution

PredictX AI leverages Machine Learning algorithms to analyze machine sensor readings and accurately predict equipment failures before they occur.

The platform provides:

- Machine Failure Prediction
- Failure Probability
- Machine Health Score
- Risk Level Classification
- Explainable AI Insights
- Maintenance Recommendations
- Interactive Analytics Dashboard

---

# 🏗 System Architecture

```
                    Industrial Sensor Data
                              │
                              ▼
                   Data Validation & Cleaning
                              │
                              ▼
                     Feature Engineering
                              │
                              ▼
                 Machine Learning Model
                              │
        ┌──────────────┬──────────────┬──────────────┐
        ▼              ▼              ▼
 Failure Prediction  Health Score   Risk Level
        │
        ▼
 Explainable AI (SHAP)
        │
        ▼
 Maintenance Recommendation Engine
        │
        ▼
     Streamlit Dashboard
```

---

# 🔄 Machine Learning Workflow

```
Dataset

↓

Data Preprocessing

↓

Exploratory Data Analysis

↓

Feature Engineering

↓

Class Balancing (SMOTE)

↓

Model Training

↓

Hyperparameter Tuning

↓

Model Evaluation

↓

Explainable AI (SHAP)

↓

Recommendation Engine

↓

Deployment (Streamlit)
```

---

# ✨ Key Features

## 🤖 Machine Learning

- Predict Machine Failure
- Estimate Failure Probability
- Machine Health Score
- Risk Level Classification

---

## 🧠 Explainable AI

- SHAP Summary Plot
- Feature Importance Analysis
- Local Prediction Explanations
- Transparent Model Decisions

---

## 📊 Dashboard

- Interactive Streamlit Interface
- Single Machine Prediction
- Batch CSV Prediction
- Analytics Dashboard
- Download Prediction Results

---

## 🔧 Recommendation Engine

- Intelligent Maintenance Suggestions
- Inspection Recommendations
- Maintenance Priority Level
- Preventive Maintenance Actions

---

# 📂 Project Structure

```
PredictX-AI/

│── dataset/
│── notebooks/
│── models/
│── outputs/
│── src/
│── images/
│── app.py
│── requirements.txt
│── README.md
│── LICENSE
```

---

# 🛠 Technology Stack

| Category | Technologies |
|------------|--------------------------------|
| Language | Python |
| Machine Learning | Scikit-Learn, XGBoost, Random Forest |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib, Plotly |
| Explainable AI | SHAP |
| Dashboard | Streamlit |
| Model Serialization | Joblib |
| Development | Google Colab |
| Version Control | Git & GitHub |

---

# 📈 Machine Learning Pipeline

- Data Collection
- Data Cleaning
- Missing Value Handling
- Feature Engineering
- Exploratory Data Analysis
- Class Imbalance Handling (SMOTE)
- Model Training
- Hyperparameter Tuning
- Model Evaluation
- Explainable AI
- Model Deployment

---

# 📊 Model Performance

| Metric | Score |
|---------|--------|
| Accuracy | **98.85%** |
| Precision | **92.45%** |
| Recall | **72.06%** |
| F1 Score | **80.99%** |
| ROC-AUC | **98.69%** |

> **Note:** The model achieves excellent overall accuracy and ROC-AUC while maintaining high precision. Future improvements will focus on increasing recall to detect an even greater proportion of machine failures.

---

# 📷 Dashboard Preview

## Home Dashboard

> *(Add Screenshot Here)*

---

## Prediction Dashboard

> *(Add Screenshot Here)*

---

## SHAP Explainability

> *(Add Screenshot Here)*

---

## Feature Importance

> *(Add Screenshot Here)*

---

## Confusion Matrix

> *(Add Screenshot Here)*

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/PredictX-AI.git
```

Move into the project directory

```bash
cd PredictX-AI
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

# 📖 Usage

1. Launch the Streamlit application.
2. Upload industrial sensor data (CSV) or enter values manually.
3. Predict machine failure.
4. View:
   - Failure Probability
   - Machine Health Score
   - Risk Classification
   - SHAP Explanation
   - Maintenance Recommendation
5. Download prediction results as CSV.

---

# 📊 Skills Demonstrated

- Machine Learning
- Predictive Analytics
- Data Cleaning
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Classification Algorithms
- Hyperparameter Tuning
- Model Evaluation
- Explainable AI (SHAP)
- Dashboard Development
- Data Visualization
- Git & GitHub
- End-to-End ML Pipeline

---

# 📌 Future Enhancements

- Real-Time IoT Sensor Integration
- Remaining Useful Life (RUL) Prediction
- Cloud Deployment (AWS / Azure / GCP)
- MQTT-Based Live Sensor Streaming
- AI-Powered Maintenance Assistant
- Mobile Application
- Predictive Maintenance Scheduling
- Email & SMS Alerts

---

# 🎓 Learning Outcomes

Through this project, the following concepts were explored and implemented:

- End-to-End Machine Learning Workflow
- Industrial Predictive Maintenance
- Explainable Artificial Intelligence (XAI)
- Data Preprocessing Techniques
- Feature Engineering
- Model Selection & Comparison
- Performance Evaluation
- Dashboard Development
- Production-Ready ML Deployment
- Version Control with GitHub

---

# 👨‍💻 Author

**Debjit Chowdhury**

B.Tech Computer Science Engineering

Machine Learning • Artificial Intelligence • Data Science

📧 Email: chowdhurydebjit421@gmail.com

---

# 🎓 Capstone Project

This project was developed as the **Capstone Project** for the **Internship Program (2026)** conducted by **upSkill Campus** in collaboration with **UniConverge Technologies Pvt. Ltd.**

The capstone focused on applying **Data Science** and **Machine Learning** concepts to solve a real-world industrial problem through an end-to-end predictive analytics solution. The project demonstrates the complete machine learning workflow, including data preprocessing, exploratory data analysis, feature engineering, model development, evaluation, explainable AI, and deployment using an interactive dashboard.

**Internship Details**

- **Internship Position:** Data Science And Machine Learning Intern 
- **Capstone Project:** PredictX AI – Explainable Industrial Predictive Maintenance Platform
- **Domain:** Data Science & Machine Learning
- **Organized by:** upSkill Campus
- **Industry Partner:** UniConverge Technologies Pvt. Ltd.
- **Duration:** 4 - 6 Weeks (Internship 2026)

---

# ⭐ If you found this project useful, consider giving it a star!
