# 🎓 Student Performance Predictor

An end-to-end Machine Learning project that predicts students' final Mathematics grades using demographic, academic, family, and lifestyle information.

Built using Python, Scikit-learn, and Streamlit, this project demonstrates the complete ML workflow — from exploratory data analysis and model development to deployment.

<p align="center">
  <a href="https://student-performance-predictor-nitw.streamlit.app/">
    <strong>🚀 Try the Live Application</strong>
  </a>
</p>

## 📌 Project Overview

The objective is to estimate a student's final Mathematics grade (`G3`) on a scale of 0–20 using information available about the student, including their previous academic performance.

The project compares multiple regression algorithms and selects a tuned Lasso Regression model based on its performance on a held-out test set.

## ✨ Features

- Exploratory Data Analysis (EDA)
- Data preprocessing using Scikit-learn pipelines
- Comparison of Linear Regression, Ridge, and Lasso Regression
- Hyperparameter tuning using GridSearchCV
- Cross-validation and model evaluation
- Input validation and error handling
- Interactive Streamlit application
- Saved preprocessing and prediction pipeline using Joblib

## 📊 Dataset

**Source:** [UCI Machine Learning Repository — Student Performance](https://doi.org/10.24432/C5TG7T)

- 395 student records
- 33 original features
- Target variable: `G3` (final Mathematics grade)
- Grade range: 0–20
- No missing values in the original dataset

**Dataset license:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

**Citation:**

Cortez, P. and Silva, A. (2008). Using Data Mining to Predict Secondary School Student Performance.

## 🖥️ Application Screenshots

### Application Home

![Application Home](screenshots/app_home.png)

### Student Details

| Academic and Personal Details | Family and Study Details |
|---|---|
| ![Student Details 1](screenshots/student_details_1.png) | ![Student Details 2](screenshots/student_details_2.png) |

![Lifestyle Details](screenshots/student_details_3.png)

### Prediction Result

![Prediction Result](screenshots/prediction_result.png)

## 🧠 Machine Learning Approach

### Models Evaluated

- Linear Regression
- Ridge Regression
- Lasso Regression

The preprocessing pipeline uses:
- StandardScaler for numerical features
- OneHotEncoder for nominal categorical features
- Lasso Regression for prediction and feature selection

Hyperparameter tuning was performed using GridSearchCV.

### Final Model: Lasso Regression

The selected model achieved the following results on the held-out test set:

| Metric | Test Result |
|---|---:|
| MAE | 1.18 |
| RMSE | 2.06 |
| R² Score | 0.793 |

**Interpretation:**

- MAE of 1.18 means the average absolute prediction error was approximately 1.18 grade points on the test set.
- RMSE of 2.06 gives greater weight to larger prediction errors.
- R² of 0.793 indicates that the model explains approximately 79.3% of the variation in test-set grades.

### Important Finding

The previous-period grades (`G1` and `G2`) are highly informative predictors of the final grade (`G3`).

This demonstrates how previous academic performance can help estimate subsequent performance.

However, it also means the model's usefulness depends heavily on having those previous grades available.

## 🛠️ Tech Stack

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib
- Jupyter Notebook

## 📁 Project Structure

```text
student-performance-predictor/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── student-mat.csv
│
├── models/
│   └── lasso_student_performance.joblib
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_zero_grade_sensitivity.ipynb
│   ├── test.ipynb
│   └── testing.ipynb
│
└── src/
    └── predict.py
```

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/utkarshkumargupta06/student-performance-predictor.git
```

### 2. Navigate to the project directory

```bash
cd student-performance-predictor
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## ⚠️ Limitations

- Predictions are estimates, not official student grades.
- The dataset contains only 395 records and may not represent all student populations.
- Model performance depends on the distribution of the training data.
- G1 and G2 are important predictors, so both are required as inputs.
- Regression predictions are not inherently restricted to the 0–20 grade range.
- The model identifies statistical relationships, not causal effects.

## 🔮 Future Improvements

- Add prediction explanations using model coefficients or explainability techniques.
- Add automated model testing.
- Improve visualizations and prediction insights.
- Experiment with additional regression algorithms.
- Improve deployment monitoring and reproducibility.

## 👨‍💻 Author

**Utkarsh Kumar Gupta**

CSE Student | NIT Warangal

[GitHub Profile](https://github.com/utkarshkumargupta06)

---

If you find this project interesting, feel free to explore the repository and try the live application!