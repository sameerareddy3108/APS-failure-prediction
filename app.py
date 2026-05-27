import streamlit as st
import joblib
import numpy as np

model = joblib.load("model/model.pkl")

st.title("APS Failure Prediction")

st.write(
    "Enter sensor values separated by commas"
)

input_data = st.text_input(
    "Sensor Values"
)

if st.button("Predict"):

    try:

      values = list(
            map(float, input_data.split(","))
        )

      data = np.array([values])

      probability = model.predict_proba(data)[0][1]

      st.write(f"Failure Probability: {probability:.2f}")

      if probability > 0.3:

         st.error("Failure Detected")

      else:

         st.success("No Failure Detected")

      if prediction[0] == 1:

            st.error("Failure Detected")

      else:

            st.success("No Failure Detected")

    except Exception as e:

        st.error(str(e))