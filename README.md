# ATS Resume Analyzer - NLP-based text processing, keyword matching, Pandas, Scikit-learn, and Streamlit to generate resume compatibility scores.

A Python-based ATS Resume Analyzer that extracts resume content from PDF files and compares it with job descriptions.
Uses NLP-based text processing, keyword matching, Pandas, Scikit-learn, and Streamlit to generate resume compatibility scores.

## Features
- Upload PDF and TXT resumes
- Extract resume text
- Analyze job description keywords
- Identify matched and missing technical skills
- Calculate ATS compatibility score
- Download analysis reports in CSV format

## Technologies Used
- Python
- Streamlit
- Pandas
- PyPDF
- Scikit-learn

## Installation

```bash
pip install -r requirements.txt
```

## Run Application

```bash
streamlit run app.py
```

## Note
This application uses keyword-based matching to estimate resume compatibility. It is not a commercial ATS system.
