# 🌙 Sleep Health & Lifestyle Prediction System

A Machine Learning–based system that predicts **Sleep Quality** and **Sleep Disorder risk** using daily lifestyle and health-related features.

---

## 📌 Project Overview

Sleep health is strongly affected by daily habits such as physical activity, stress level, and sleep duration.  
This project aims to build an intelligent yet lightweight system that:

1. **Predicts Sleep Quality** (Regression Task)
2. **Predicts Sleep Disorder Risk** (Classification Task)
3. Provides **personalized recommendations** based on user inputs and predictions

The system is implemented as an interactive **Streamlit web application**.

---

## 🎯 Objectives

- Analyze the relationship between lifestyle factors and sleep health
- Build accurate ML models without Deep Learning
- Predict:
  - Sleep Quality Score (0–10)
  - Sleep Disorder (Yes / No)
- Provide actionable recommendations for better sleep habits
- Deploy the solution as a user-friendly web app

---

## 📊 Dataset

**Sleep Health and Lifestyle Dataset**  
Source: Kaggle  
Link: https://www.kaggle.com/datasets/uom190346a/sleep-health-and-lifestyle-dataset

### Main Features Used:
- Gender
- Age
- Occupation
- Sleep Duration
- Physical Activity Level
- Stress Level
- BMI Category
- Heart Rate
- Daily Steps
- Blood Pressure (Systolic & Diastolic)

### Targets:
- **Quality of Sleep** (Regression)
- **Sleep Disorder** (Classification)

---

## 🧠 Machine Learning Models

### 🔹 Sleep Quality Prediction
- Linear Regression
- Ridge Regression
- Random Forest Regressor
- Gradient Boosting Regressor
- Support Vector Regressor (SVR)

📌 Final selection based on MAE, R², and cross-validation results.

---

### 🔹 Sleep Disorder Prediction
- Logistic Regression
- Random Forest Classifier

---

## ⚙️ Data Preprocessing

- Handling missing values
- Feature engineering:
  - Blood Pressure → Systolic & Diastolic
- Encoding categorical variables
- Scaling numerical features using **StandardScaler**
- Pipelines used to prevent data leakage

---

## 📈 Evaluation Metrics

### Regression:
- Mean Absolute Error (MAE)
- R² Score

### Classification:
- Accuracy
- Precision
- Recall
- F1-score
- Cross-validation

---

## 💡 Recommendation System

The application generates **personalized recommendations** based on:
- Predicted sleep quality
- Stress level
- Physical activity
- Sleep duration
- BMI category
- Sleep disorder risk

Example:
- Increase sleep duration
- Reduce stress
- Improve physical activity
- Consult a healthcare specialist if needed

---

## 🖥️ Web Application (Streamlit)

Features:
- Clean and professional UI
- Single user input form
- Sequential prediction:
  1. Sleep Quality
  2. Sleep Disorder
- Progress bar and status indicators
- Personalized recommendations

---

