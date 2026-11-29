
import streamlit as st
from src.predict import predict_grade


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="wide"
)


# --------------------------------------------------
# HELPER FUNCTION FOR FRIENDLY DROPDOWN LABELS
# --------------------------------------------------

def choose(label, options, descriptions=None):

    return st.selectbox(
        label,
        options,
        format_func=lambda value: (
            descriptions.get(value, str(value))
            if descriptions else str(value)
        )
    )


# --------------------------------------------------
# DROPDOWN LABELS
# --------------------------------------------------

school_labels = {
    "GP": "Gabriel Pereira",
    "MS": "Mousinho da Silveira"
}

gender_labels = {
    "M": "Male",
    "F": "Female"
}

address_labels = {
    "U": "Urban",
    "R": "Rural"
}

family_size_labels = {
    "GT3": "More than 3 members",
    "LE3": "3 or fewer members"
}

parent_status_labels = {
    "T": "Living together",
    "A": "Living apart"
}

education_labels = {
    0: "No education",
    1: "Primary education",
    2: "5th to 9th grade",
    3: "Secondary education",
    4: "Higher education"
}

job_labels = {
    "teacher": "Teacher",
    "health": "Healthcare",
    "services": "Services",
    "at_home": "At home",
    "other": "Other"
}

guardian_labels = {
    "mother": "Mother",
    "father": "Father",
    "other": "Other"
}

reason_labels = {
    "home": "Close to home",
    "reputation": "School reputation",
    "course": "Course preference",
    "other": "Other"
}

yes_no_labels = {
    "yes": "Yes",
    "no": "No"
}

studytime_labels = {
    1: "Less than 2 hours",
    2: "2 to 5 hours",
    3: "5 to 10 hours",
    4: "More than 10 hours"
}

traveltime_labels = {
    1: "Less than 15 minutes",
    2: "15 to 30 minutes",
    3: "30 minutes to 1 hour",
    4: "More than 1 hour"
}

scale_labels = {
    1: "1 - Very low / very poor",
    2: "2 - Low / poor",
    3: "3 - Average",
    4: "4 - High / good",
    5: "5 - Very high / excellent"
}


# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.title("🎓 Student Performance Predictor")

st.write(
    "Estimate a student's final Mathematics grade "
    "using a trained Machine Learning model."
)

st.caption(
    "Enter the student's information below to generate a prediction."
)

st.divider()


# --------------------------------------------------
# STUDENT INPUT FORM
# --------------------------------------------------

with st.form("student_form"):

    # ACADEMIC DETAILS

    st.header("📚 Academic Details")

    col1, col2 = st.columns(2)

    with col1:

        age = st.number_input(
            "Age",
            min_value=15,
            max_value=22,
            value=17
        )

        absences = st.number_input(
            "Number of Absences",
            min_value=0,
            value=4
        )

    with col2:

        G1 = st.number_input(
            "First Period Grade (G1)",
            min_value=0,
            max_value=20,
            value=12
        )

        G2 = st.number_input(
            "Second Period Grade (G2)",
            min_value=0,
            max_value=20,
            value=13
        )


    st.divider()


    # PERSONAL DETAILS

    st.header("👤 Personal Details")

    col1, col2 = st.columns(2)

    with col1:

        school = choose(
            "School",
            ["GP", "MS"],
            school_labels
        )

        sex = choose(
            "Gender",
            ["M", "F"],
            gender_labels
        )

        address = choose(
            "Address Type",
            ["U", "R"],
            address_labels
        )

    with col2:

        famsize = choose(
            "Family Size",
            ["GT3", "LE3"],
            family_size_labels
        )

        Pstatus = choose(
            "Parents' Cohabitation Status",
            ["T", "A"],
            parent_status_labels
        )


    st.divider()


    # FAMILY DETAILS

    st.header("👨‍👩‍👦 Family Details")

    col1, col2 = st.columns(2)

    with col1:

        Medu = choose(
            "Mother's Education",
            [0, 1, 2, 3, 4],
            education_labels
        )

        Mjob = choose(
            "Mother's Job",
            ["teacher", "health", "services", "at_home", "other"],
            job_labels
        )

        guardian = choose(
            "Student's Guardian",
            ["mother", "father", "other"],
            guardian_labels
        )

        famsup = choose(
            "Family Educational Support",
            ["yes", "no"],
            yes_no_labels
        )

    with col2:

        Fedu = choose(
            "Father's Education",
            [0, 1, 2, 3, 4],
            education_labels
        )

        Fjob = choose(
            "Father's Job",
            ["teacher", "health", "services", "at_home", "other"],
            job_labels
        )

        reason = choose(
            "Reason for Choosing School",
            ["home", "reputation", "course", "other"],
            reason_labels
        )


    st.divider()


    # STUDY AND SUPPORT DETAILS

    st.header("📖 Study and Support Details")

    col1, col2 = st.columns(2)

    with col1:

        studytime = choose(
            "Weekly Study Time",
            [1, 2, 3, 4],
            studytime_labels
        )

        failures = st.selectbox(
            "Number of Past Class Failures",
            [0, 1, 2, 3]
        )

        schoolsup = choose(
            "Extra Educational Support",
            ["yes", "no"],
            yes_no_labels
        )

        paid = choose(
            "Extra Paid Classes",
            ["yes", "no"],
            yes_no_labels
        )

    with col2:

        activities = choose(
            "Extra-curricular Activities",
            ["yes", "no"],
            yes_no_labels
        )

        nursery = choose(
            "Attended Nursery School",
            ["yes", "no"],
            yes_no_labels
        )

        higher = choose(
            "Wants to Pursue Higher Education",
            ["yes", "no"],
            yes_no_labels
        )

        internet = choose(
            "Internet Access at Home",
            ["yes", "no"],
            yes_no_labels
        )


    st.divider()


    # LIFESTYLE DETAILS

    st.header("⚽ Lifestyle Details")

    col1, col2 = st.columns(2)

    with col1:

        traveltime = choose(
            "Travel Time to School",
            [1, 2, 3, 4],
            traveltime_labels
        )

        famrel = choose(
            "Family Relationship Quality",
            [1, 2, 3, 4, 5],
            scale_labels
        )

        freetime = choose(
            "Free Time After School",
            [1, 2, 3, 4, 5],
            scale_labels
        )

        goout = choose(
            "Going Out with Friends",
            [1, 2, 3, 4, 5],
            scale_labels
        )

    with col2:

        Dalc = choose(
            "Workday Alcohol Consumption",
            [1, 2, 3, 4, 5],
            scale_labels
        )

        Walc = choose(
            "Weekend Alcohol Consumption",
            [1, 2, 3, 4, 5],
            scale_labels
        )

        health = choose(
            "Current Health Status",
            [1, 2, 3, 4, 5],
            scale_labels
        )

        romantic = choose(
            "In a Romantic Relationship",
            ["yes", "no"],
            yes_no_labels
        )


    st.divider()


    # SUBMIT BUTTON

    submitted = st.form_submit_button(
        "🔮 Predict Final Grade",
        use_container_width=True
    )


# --------------------------------------------------
# PREDICTION
# --------------------------------------------------

if submitted:

    student = {

        "age": age,
        "absences": absences,
        "G1": G1,
        "G2": G2,

        "Medu": Medu,
        "Fedu": Fedu,
        "traveltime": traveltime,
        "studytime": studytime,
        "failures": failures,
        "famrel": famrel,
        "freetime": freetime,
        "goout": goout,
        "Dalc": Dalc,
        "Walc": Walc,
        "health": health,

        "school": school,
        "sex": sex,
        "address": address,
        "famsize": famsize,
        "Pstatus": Pstatus,
        "Mjob": Mjob,
        "Fjob": Fjob,
        "reason": reason,
        "guardian": guardian,
        "schoolsup": schoolsup,
        "famsup": famsup,
        "paid": paid,
        "activities": activities,
        "nursery": nursery,
        "higher": higher,
        "internet": internet,
        "romantic": romantic

    }

    try:

        prediction = predict_grade(student)

        percentage = prediction / 20 * 100

        st.divider()

        st.header("🎯 Prediction Dashboard")

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Predicted Final Grade",
                f"{prediction:.2f} / 20"
            )

        with col2:

            st.metric(
                "Percentage of Grade Scale",
                f"{percentage:.1f}%"
            )

        progress = max(0.0, min(float(prediction) / 20, 1.0))

        st.progress(progress)

        if 0 <= prediction <= 20:

            st.success(
                f"The model predicts a final grade of "
                f"{prediction:.2f} out of 20."
            )

        else:

            st.warning(
                "The model produced a prediction outside "
                "the dataset's 0–20 grade scale. "
                "This is an unbounded regression prediction."
            )

        st.caption(
            "This is a machine learning estimate, "
            "not an official student grade."
        )

    except ValueError as error:

        st.error(str(error))


# --------------------------------------------------
# MODEL INFORMATION
# --------------------------------------------------

st.divider()

st.subheader("🤖 About the Machine Learning Model")

st.write(
    "This application uses a tuned Lasso Regression pipeline "
    "trained on the UCI Student Performance dataset."
)

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Test MAE",
        "1.18",
        help="Mean Absolute Error. Lower is better."
    )

with col2:

    st.metric(
        "Test RMSE",
        "2.06",
        help="Root Mean Squared Error. Lower is better."
    )

with col3:

    st.metric(
        "Test R²",
        "0.793",
        help="Coefficient of determination. Higher is generally better."
    )

st.caption(
    "Metrics are from the held-out test set used during model evaluation. "
    "They describe overall test performance, not the accuracy of an "
    "individual prediction."
)
