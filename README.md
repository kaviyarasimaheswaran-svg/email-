# 📧 Spam Email Detection using Machine Learning

## 📌 Project Overview

This project is a Spam Email Detection web application built using Machine Learning. It predicts whether a given email or message is **Spam** or **Not Spam (Ham)** using a trained Naive Bayes model.

The application is developed in Python and can be run using Streamlit.

---

## 🚀 Features

- Detects Spam and Non-Spam emails
- User-friendly web interface
- Fast prediction using trained ML model
- Uses CountVectorizer for text preprocessing
- Simple and lightweight application

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- Pickle

---

## 📂 Project Structure

```
Spam-Email-Detection/
│
├── app.py              # Streamlit Application
├── nb_model.pkl        # Trained Naive Bayes Model
├── vectorizer.pkl      # CountVectorizer Model
└── README.md           # Project Documentation
```

---

## 📦 Installation

Clone the repository

```bash
git clone https://github.com/kaviyarasimaheswaran-svg/email.git
```

Move into the project folder

```bash
cd email
```

Install the required packages

```bash
pip install streamlit pandas numpy scikit-learn
```

---

## ▶️ Run the Project

Execute the following command:

```bash
streamlit run app.py
```

The application will open automatically in your browser.

---

## 💻 How It Works

1. Enter an email or SMS message.
2. Click the **Predict** button.
3. The model preprocesses the text.
4. The trained Naive Bayes model predicts whether the message is:
   - ✅ Not Spam (Ham)
   - 🚫 Spam

---

## 📊 Machine Learning Model

- Algorithm: Multinomial Naive Bayes
- Text Vectorization: CountVectorizer
- Model Storage: Pickle (.pkl)

---

## 📁 Files Description

| File | Description |
|------|-------------|
| app.py | Main Streamlit application |
| nb_model.pkl | Trained Naive Bayes model |
| vectorizer.pkl | Text vectorizer |
| README.md | Project documentation |

---

## 🎯 Future Improvements

- Add Email Subject prediction
- Improve model accuracy
- Deploy on Streamlit Cloud
- Support multiple languages
- Add confidence score for predictions

---

## 👩‍💻 Author

**Kaviyarasi Maheswaran**

GitHub:
https://github.com/kaviyarasimaheswaran-svg

---

## ⭐ If you like this project

Give this repository a ⭐ on GitHub.

Thank You!
