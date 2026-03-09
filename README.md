# Loan Prediction App

A web application built with **Streamlit** that predicts whether a loan will be approved based on user-provided financial and personal details. This project leverages a **machine learning model** trained on historical loan data to provide accurate predictions in real-time.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Dataset](#dataset)
- [Model Information](#model-information)
- [Installation](#installation)
- [Usage](#usage)
- [Folder Structure](#folder-structure)
- [Screenshots](#screenshots)
- [Future Improvements](#future-improvements)
- [Author](#author)

---

## Project Overview

Many individuals face uncertainty when applying for loans. This project aims to predict the likelihood of loan approval based on factors like:

- Annual income
- Credit score (CIBIL)
- Employment status
- Assets value (residential, commercial, luxury, bank)
- Loan amount and term
- Number of dependents
- Education status

By using historical data and machine learning, the application provides instant predictions to help users understand their chances of loan approval.

---

## Features

- **Predict Loan Status**: Input user details and get instant predictions (Approved / Rejected)
- **User-friendly Interface**: Easy-to-use forms built with Streamlit
- **Interactive**: Real-time output updates based on input
- **Lightweight**: Runs smoothly on Streamlit Cloud or locally

---

## Dataset

The model is trained on a dataset with the following features:

| Column                     | Description |
|-----------------------------|-------------|
| no_of_dependents            | Number of dependents |
| education                   | Education status |
| self_employed               | Employment type |
| income_annum                | Annual income |
| loan_amount                 | Loan amount applied |
| loan_term                   | Loan term (months) |
| cibil_score                 | Credit score |
| residential_assets_value    | Value of residential assets |
| commercial_assets_value     | Value of commercial assets |
| luxury_assets_value         | Value of luxury assets |
| bank_asset_value            | Value of bank deposits |
| loan_status                 | Loan approval status (Target variable) |

---

## Model Information

- **Model Used**: Random Forest Classifier  
- **Accuracy**: ~98% on test data  
- **Metrics**: Precision, Recall, F1-score, Confusion Matrix  
- **Preprocessing**:
  - Label Encoding for categorical features
  - Feature scaling using standardization
  - Handling class imbalance with class weights

---

## Installation (Optional for Local Use)

1. **Clone the repository**:
```bash
git clone https://github.com/YourUsername/loan-prediction-app.git
