# ❤️ LifeBeatAI – Heart Disease Prediction System

## 📌 Overview

**LifeBeatAI** is a machine learning-based web application that predicts the risk of heart disease using patient health data.
The system acts as a **clinical decision support tool**, helping users assess potential cardiac risk based on key medical indicators.

This project was developed as part of the **Artificial Intelligence Applications in Healthcare** course.

---

## 🚀 Features

* 🧠 Machine Learning-based prediction (Logistic Regression)
* 📊 Data preprocessing and feature scaling
* 🌐 Interactive web interface using Streamlit
* ⚡ Real-time prediction (High Risk / Low Risk)
* 🏥 User-friendly medical input system
* 🔒 Consistent prediction using saved model and scaler

---

## 🧠 How It Works

```text
User Input → Data Preprocessing → Scaling → ML Model → Prediction → Result
```

* User enters patient details (age, BP, cholesterol, etc.)
* Data is transformed using StandardScaler
* Trained Logistic Regression model predicts risk
* Output is displayed as:

  * ⚠️ High Risk
  * ❤️ Low Risk

---

## 📂 Project Structure

```text
LifeBeatAI/
│── data/                # Dataset
│── model/
│   ├── heart_model.pkl # Trained ML model
│   ├── scaler.pkl      # Scaler for preprocessing
│   ├── features.pkl    # Feature schema
│── train.py            # Model training script
│── predict.py          # Prediction script
│── app.py              # Streamlit web app
│── requirements.txt    # Dependencies
│── README.md
```

---

## 🛠️ Technologies Used

* Python 🐍
* Scikit-learn
* Pandas & NumPy
* Streamlit
* Joblib

---

## 📊 Machine Learning Details

* Model: Logistic Regression
* Accuracy: ~72%
* Evaluation:

  * Accuracy Score
  * Confusion Matrix
  * Classification Report

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/LifeBeatAI.git
cd LifeBeatAI
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Run Application

```bash
streamlit run app.py
```

---

## 🧪 Example Inputs

### 🟢 Low Risk

* Age: 30
* BP: 110 / 70
* Cholesterol: Normal
* Glucose: Normal
* Lifestyle: Active

👉 Output: **Low Risk ❤️**

---

### 🔴 High Risk

* Age: 60
* BP: 160 / 100
* Cholesterol: High
* Glucose: High
* Lifestyle: Inactive

👉 Output: **High Risk ⚠️**

---

## 🎯 Learning Outcomes

* Understanding of healthcare datasets (EHR-like data)
* Data preprocessing and feature engineering
* Model training and evaluation
* Handling real-world ML issues (scaling, convergence)
* Building end-to-end AI application
* Deploying ML model using Streamlit

---

## ⚠️ Disclaimer

This project is for **educational purposes only** and should not be used for real medical diagnosis.
Always consult a qualified healthcare professional.

---

## 👨‍💻 Author

**Aamad Naseem**
MS AI Engineering
COMSATS University Islamabad, Abbottabad

---

## ⭐ Future Improvements

* Improve model accuracy using advanced algorithms
* Add more medical features
* Deploy on cloud (Streamlit Cloud / AWS)
* Add explainability (SHAP, feature importance)
* Enhance UI/UX

---

## 💡 Acknowledgment

This project is developed as part of coursework in
**Artificial Intelligence Applications in Healthcare**

---

If you want, I can also:

* Create **GitHub repo structure**
* Add **badges + screenshots**
* Help you deploy online 🌐

Just tell me 👍
