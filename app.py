import streamlit as st
import pandas as pd

from model import predict_health
from database import (
    create_table,
    insert_patient,
    get_patients,
    update_patient,
    delete_patient
)

from validation import (
    is_valid_email,
    is_valid_name
)

# Create database table
create_table()

# Page Settings
st.set_page_config(page_title="Health Prediction App")

st.title("🏥 Health Prediction Application")

# ==========================
# ADD PATIENT
# ==========================

st.header("Add Patient")

name = st.text_input("Full Name")
dob = st.date_input("Date of Birth")
email = st.text_input("Email Address")

glucose = st.number_input("Glucose", min_value=0.0)
haemoglobin = st.number_input("Haemoglobin", min_value=0.0)
cholesterol = st.number_input("Cholesterol", min_value=0.0)

if st.button("Save Patient"):

    if not is_valid_name(name):
        st.error("Name cannot be empty")

    elif not is_valid_email(email):
        st.error("Please enter a valid email address")

    else:

        prediction = predict_health(
            glucose,
            haemoglobin,
            cholesterol
        )

        insert_patient(
            name,
            dob,
            email,
            glucose,
            haemoglobin,
            cholesterol,
            prediction
        )

        st.success("Patient Saved Successfully")
        st.write("Prediction:", prediction)

# ==========================
# VIEW RECORDS
# ==========================

st.header("Patient Records")

records = get_patients()

if records:

    df = pd.DataFrame(
        records,
        columns=[
            "ID",
            "Name",
            "DOB",
            "Email",
            "Glucose",
            "Haemoglobin",
            "Cholesterol",
            "Remarks"
        ]
    )

    st.dataframe(df, use_container_width=True)

else:
    st.info("No patient records found.")

# ==========================
# UPDATE PATIENT
# ==========================

st.header("Update Patient")

update_id = st.number_input(
    "Patient ID to Update",
    min_value=1,
    step=1,
    key="update_id"
)

new_name = st.text_input(
    "New Name",
    key="new_name"
)

new_dob = st.date_input(
    "New DOB",
    key="new_dob"
)

new_email = st.text_input(
    "New Email",
    key="new_email"
)

new_glucose = st.number_input(
    "New Glucose",
    min_value=0.0,
    key="new_glucose"
)

new_haemoglobin = st.number_input(
    "New Haemoglobin",
    min_value=0.0,
    key="new_haemoglobin"
)

new_cholesterol = st.number_input(
    "New Cholesterol",
    min_value=0.0,
    key="new_cholesterol"
)

if st.button("Update Patient"):

    prediction = predict_health(
        new_glucose,
        new_haemoglobin,
        new_cholesterol
    )

    update_patient(
        update_id,
        new_name,
        new_dob,
        new_email,
        new_glucose,
        new_haemoglobin,
        new_cholesterol,
        prediction
    )

    st.success("Patient Updated Successfully")

# ==========================
# DELETE PATIENT
# ==========================

st.header("Delete Patient")

delete_id = st.number_input(
    "Patient ID to Delete",
    min_value=1,
    step=1,
    key="delete_id"
)

if st.button("Delete Patient"):
    delete_patient(delete_id)
    st.success("Patient Deleted Successfully")