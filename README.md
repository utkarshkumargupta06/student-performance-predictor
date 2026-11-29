
# Student Performance Predictor 🎓

An end-to-end Machine Learning project that predicts students' final Mathematics grades using demographic, academic, family, and lifestyle information.

The project uses a tuned Lasso Regression model and a Streamlit web application to generate predictions interactively.

## Features

- Exploratory Data Analysis (EDA)
- Data preprocessing using Scikit-learn
- Linear Regression, Ridge and Lasso comparison
- Hyperparameter tuning using GridSearchCV
- Cross-validation
- Model evaluation
- Input validation
- Interactive Streamlit web application
- Saved ML pipeline using Joblib

## Dataset

UCI Student Performance Dataset.

- 395 student records
- 33 original columns
- Target variable: G3 (final Mathematics grade)
- Grade scale: 0–20
Source: [UCI Machine Learning Repository - Student Performance](https://doi.org/10.24432/C5TG7T)

License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Dataset attribution: Cortez, P. and Silva, A. (2008).

## Machine Learning Model

Selected model: Lasso Regression

| Metric | Test Result |
|---|---:|
| MAE | 1.18 |
| RMSE | 2.06 |
| R² | 0.793 |

The model uses G1 and G2, along with other student attributes, to predict G3.

## Tech Stack

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib

## Project Structure

```text
student-performance-predictor/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
├── models/
├── notebooks/
└── src/
    └── predict.py
```

## Run Locally

1. Clone the repository:

```bash
git clone https://github.com/utkarshkumargupta06/student-performance-predictor.git
```

2. Navigate to the project:

```bash
cd student-performance-predictor
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Start the application:

```bash
streamlit run app.py
```

## Limitations

- Predictions are estimates, not official student grades.
- Model performance depends on the dataset and its distribution.
- The model's evaluation metrics do not guarantee individual prediction accuracy.
- G1 and G2 are important predictors, so this application is intended for predictions when those grades are available.

## Future Improvements

- Improve UI/UX
- Add prediction visualizations
- Deploy the application online
- Explore additional regression models

## Author

Utkarsh Kumar Gupta
