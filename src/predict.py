
import pandas as pd
import joblib
from pathlib import Path
import math
import numbers
# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load saved model
MODEL_PATH = BASE_DIR / "models" / "lasso_student_performance.joblib"

model = joblib.load(MODEL_PATH)

# Features expected by the model
FEATURES = [
    "age", "absences", "G1", "G2",
    "Medu", "Fedu", "traveltime", "studytime",
    "failures", "famrel", "freetime", "goout",
    "Dalc", "Walc", "health",
    "school", "sex", "address", "famsize", "Pstatus",
    "Mjob", "Fjob", "reason", "guardian",
    "schoolsup", "famsup", "paid", "activities",
    "nursery", "higher", "internet", "romantic"
]




def validate_student(student_data):

    # 1. Check input type
    if not isinstance(student_data, dict):
        raise ValueError("Student data must be a dictionary.")

    # 2. Check unexpected features
    extra_features = [
        feature for feature in student_data
        if feature not in FEATURES
    ]

    if extra_features:
        raise ValueError(
            f"Unexpected features: {extra_features}"
        )

    # 3. Check missing features
    missing_features = [
        feature for feature in FEATURES
        if feature not in student_data
    ]

    if missing_features:
        raise ValueError(
            f"Missing features: {missing_features}"
        )

    # 4. Check empty and missing values
    for feature, value in student_data.items():

        if value is None:
            raise ValueError(f"{feature} cannot be empty.")

        if isinstance(value, (float,)) and math.isnan(value):
            raise ValueError(f"{feature} cannot be NaN.")

    # 5. Check numeric data types
    numeric_features = [
        "age", "absences", "G1", "G2",
        "Medu", "Fedu", "traveltime", "studytime",
        "failures", "famrel", "freetime", "goout",
        "Dalc", "Walc", "health"
    ]

    for feature in numeric_features:

        value = student_data[feature]

        if isinstance(value, bool) or not isinstance(value, numbers.Real):
            raise ValueError(
                f"{feature} must be a numeric value."
            )

    # 6. Check integer-valued features
    integer_features = numeric_features

    for feature in integer_features:

        if not float(student_data[feature]).is_integer():
            raise ValueError(
                f"{feature} must be an integer."
            )

    # 7. Check individual numeric ranges
    if not 15 <= student_data["age"] <= 22:
        raise ValueError("Age must be between 15 and 22.")

    if not 0 <= student_data["G1"] <= 20:
        raise ValueError("G1 must be between 0 and 20.")

    if not 0 <= student_data["G2"] <= 20:
        raise ValueError("G2 must be between 0 and 20.")

    if student_data["absences"] < 0:
        raise ValueError("Absences cannot be negative.")

    valid_ranges = {
        "Medu": (0, 4),
        "Fedu": (0, 4),
        "traveltime": (1, 4),
        "studytime": (1, 4),
        "failures": (0, 3),
        "famrel": (1, 5),
        "freetime": (1, 5),
        "goout": (1, 5),
        "Dalc": (1, 5),
        "Walc": (1, 5),
        "health": (1, 5)
    }

    for feature, (minimum, maximum) in valid_ranges.items():

        value = student_data[feature]

        if not minimum <= value <= maximum:
            raise ValueError(
                f"{feature} must be between {minimum} and {maximum}."
            )

    # 8. Check categorical values
    valid_categories = {
        "school": ["GP", "MS"],
        "sex": ["M", "F"],
        "address": ["U", "R"],
        "famsize": ["LE3", "GT3"],
        "Pstatus": ["T", "A"],
        "Mjob": ["teacher", "health", "services", "at_home", "other"],
        "Fjob": ["teacher", "health", "services", "at_home", "other"],
        "reason": ["home", "reputation", "course", "other"],
        "guardian": ["mother", "father", "other"],
        "schoolsup": ["yes", "no"],
        "famsup": ["yes", "no"],
        "paid": ["yes", "no"],
        "activities": ["yes", "no"],
        "nursery": ["yes", "no"],
        "higher": ["yes", "no"],
        "internet": ["yes", "no"],
        "romantic": ["yes", "no"]
    }

    for feature, allowed_values in valid_categories.items():

        if student_data[feature] not in allowed_values:
            raise ValueError(
                f"Invalid value for {feature}: {student_data[feature]}"
            )



def predict_grade(student_data):

    validate_student(student_data)

    student_df = pd.DataFrame([student_data])
    student_df = student_df[FEATURES]

    prediction = model.predict(student_df)[0]

    return float(prediction)
