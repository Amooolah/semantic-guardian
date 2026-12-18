# Semantic Guardian
### AI-Powered Data Quality and Anomaly Detection System

## Project Overview
Semantic Guardian is an intelligent data quality assessment system designed to identify data issues and detect unusual patterns using automated validation rules and Machine Learning.

## The Problem
Poor data quality can affect the reliability of analysis and decision-making.

Common challenges include:
- Missing Values
- Duplicate Records
- Logical Inconsistencies
- Unusual Data Patterns
- Difficulty assessing data quality risks

## The Solution
Semantic Guardian provides an automated solution that:

- Identifies missing values and duplicate records.
- Detects potential logical inconsistencies.
- Uses Isolation Forest for anomaly detection.
- Performs record-level risk assessment.
- Calculates a Data Quality Score.
- Generates recommendations to improve data quality.
- Exports comprehensive reports in CSV and Excel formats.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Plotly
- OpenPyXL

## Key Features
- Interactive Data Quality Dashboard
- Rule-Based Validation
- Machine Learning Anomaly Detection
- Risk Assessment
- Data Quality Recommendations
- Excel and CSV Report Generation

## Dataset
This project currently uses a synthetic sample dataset for demonstration and testing.

The dataset does not contain real personal records or official organizational data.

## Installation

git clone https://github.com/Amooolah/semantic-guardian.git
cd semantic-guardian

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt

streamlit run app.py