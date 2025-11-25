# ❤️ Heart Disease Predictor

A machine-learning web application built with **Python, Pandas, Plotly, Streamlit**, and multiple ML models including **Logistic Regression, SVM, Decision Trees, Random Forest, Gradient Search, and Best Search Tree**.

This project predicts whether a patient is likely to have **heart disease**, based on key medical parameters.

---

## 🧠 Project Overview

The Heart Disease Predictor uses multiple machine-learning models to analyze patient health data and determine the presence of cardiovascular disease.
It provides two types of predictions:

1. **Single Prediction** – Fill the form and get instant output.
2. **Bulk Prediction** – Upload a CSV file and get predictions for multiple users.

The UI is built using **Streamlit**, offering a clean, simple, interactive interface.

---

## 🧪 Features

### ✔ Machine Learning Models Used

* **Logistic Regression**
* **Support Vector Machine (SVM)**
* **Decision Tree (Best Search Tree)**
* **Random Forest Tree**
* **Gradient Search / Grid Search**
* **Gradient / Forest Optimization Models**

### ✔ App Features

* User-friendly dashboard
* Real-time prediction
* Multiple model comparison
* CSV upload for bulk predictions
* Model accuracy visualization using **Plotly**
* Downloadable prediction results

---

## 📊 Input Features

The models use the following 11 medical attributes:

| Feature        | Description                          |
| -------------- | ------------------------------------ |
| Age            | Age of patient (years)               |
| Sex            | 0 = Male, 1 = Female                 |
| ChestPainType  | 0–3 different chest pain categories  |
| RestingBP      | Resting blood pressure (mm Hg)       |
| Cholesterol    | Serum cholesterol (mg/dl)            |
| FastingBS      | 1 if fasting blood sugar > 120 mg/dl |
| RestingECG     | ECG results                          |
| MaxHR          | Maximum heart rate achieved          |
| ExerciseAngina | 1 = Yes, 0 = No                      |
| Oldpeak        | ST depression value                  |
| ST_Slope       | Slope of ST segment                  |

---

## 🛠 Technologies Used

* **Python**
* **Pandas**
* **NumPy**
* **Scikit-Learn**
* **Streamlit**
* **Plotly**
* **Pickle (model serialization)**

---

## 🚀 How to Run This Project

### 1️⃣ Install Requirements

```
pip install -r requirements.txt
```

### 2️⃣ Run the Streamlit App

```
streamlit run app.py
```

### 3️⃣ Upload CSV (Optional)

Upload a CSV with correct feature names to generate bulk predictions.

---

## 📂 Project Structure

```
├── app.py
├── models/
│   ├── LogisticR.pkl
│   ├── SVM.pkl
│   ├── best_decision_tree.pkl
│   ├── grid_search.pkl
│   ├── random_forest.pkl
├── sample_input.csv
├── heart.csv
├── requirements.txt
└── README.md
```

---

## 📈 Model Visualization

Plotly charts are used to compare model performance and Heart Disease Prediction Project using Machine Learning & Streamlit

---

## ⭐ Contributions

Pull requests are welcome!
Feel free to open an issue for suggestions or improvements.

---

## 📜 License

This project is open-source and free to use for educational purposes.
