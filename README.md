# APS Failure Prediction using Machine Learning

An end-to-end Machine Learning project for predicting Air Pressure System (APS) failures in heavy-duty Scania trucks using industrial sensor data.

The project focuses on handling highly imbalanced datasets using SMOTE and optimizing failure detection recall for predictive maintenance applications.

---

# 🚀 Project Overview

The Air Pressure System (APS) is a critical subsystem in heavy-duty trucks. Unexpected APS failures can lead to:
- vehicle breakdowns
- increased maintenance costs
- operational downtime

This project builds a predictive maintenance system capable of identifying potential APS failures using sensor data collected from trucks.

The dataset is highly imbalanced, with failure cases representing less than 2% of total records, making recall optimization extremely important.

---

# 📂 Dataset

Dataset Used:
- Scania APS Failure at Scania Trucks Dataset

Dataset Features:
- 60,000+ sensor records
- 170+ numerical sensor features
- binary classification problem:
  - `pos` → APS failure
  - `neg` → no APS failure

Dataset Link:

https://www.kaggle.com/datasets/uciml/aps-failure-at-scania-trucks-data-set

---

# 🎯 Objectives

- Handle severe class imbalance
- Improve minority-class recall
- Reduce false negatives in failure prediction
- Compare multiple machine learning models
- Deploy a working prediction application using Streamlit

---

# 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- imbalanced-learn (SMOTE)
- Streamlit
- Joblib

---

# ⚙️ Machine Learning Workflow

## 1. Data Preprocessing
- handled missing values
- converted APS `"na"` strings to proper null values
- transformed sensor columns into numeric format

## 2. Imbalanced Data Handling
Applied:
- SMOTE (Synthetic Minority Oversampling Technique)

to balance failure and non-failure classes.

## 3. Model Training
Trained and compared:
- Logistic Regression
- Random Forest
- XGBoost

## 4. Model Evaluation
Models were evaluated using:
- Recall Score
- Precision
- F1-score
- ROC-AUC Score
- Confusion Matrix

## 5. Threshold Tuning
Adjusted prediction threshold to improve:
- failure detection sensitivity
- recall performance
- reduction of false negatives

---

# 📊 Results

| Model | Recall Score |
|---|---|
| Logistic Regression | 0.94|
| Random Forest | 0.74 |
| XGBoost | 0.90 |

### Best Performing Model
✅ logistic Regression achieved the highest recall performance for APS failure detection.

---

# 📈 Visualizations

The project includes:
- class imbalance visualization
- SMOTE balanced class distribution
- confusion matrix
- model comparison graph
- feature importance analysis

---

# 🖥️ Streamlit Application

A simple Streamlit web application was developed for:
- real-time APS failure prediction
- interactive user input
- model inference demonstration

Run locally:

```bash
streamlit run app.py