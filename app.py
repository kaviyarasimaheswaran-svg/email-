import streamlit as st
import pickle

# Load Naive Bayes model
with open("nb_model.pkl", "rb") as f:
    model = pickle.load(f)

# Load vectorizer
with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

st.title("📧 Email Spam Detection using Naive Bayes")

email = st.text_area("Enter Email")

if st.button("Predict"):

    if email.strip() == "":
        st.warning("Please enter an email.")
    else:
        vector = vectorizer.transform([email])
        prediction = model.predict(vector)[0]

        # ✅ CHANGE HERE (IMPORTANT)
        if prediction == 1:
            st.error("🚫 Spam Email")
        else:
            st.success("✅ Not Spam Email")