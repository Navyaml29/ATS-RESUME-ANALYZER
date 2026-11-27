import streamlit as st
import pandas as pd
import re

from pypdf import PdfReader
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS




st.set_page_config(
    page_title="ATS Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 ATS Resume Analyzer")
st.write(
    "Analyze your resume against a job description "
    "and identify matching and missing skills."
)




TECH_SKILLS = [
    "python", "java", "sql", "mysql",
    "postgresql", "mongodb", "machine learning",
    "deep learning", "artificial intelligence",
    "natural language processing", "nlp",
    "generative ai", "genai", "llm",
    "prompt engineering", "rag",
    "pandas", "numpy", "scikit-learn",
    "tensorflow", "pytorch", "streamlit",
    "flask", "django", "fastapi",
    "rest api", "html", "css",
    "javascript", "git", "github",
    "docker", "aws", "azure",
    "data preprocessing", "data analysis",
    "data cleaning", "statistics", "oop",
    "supervised learning", "unsupervised learning",
    "model evaluation", "model training",
    "model optimization", "computer vision"
]




def extract_resume(file):

    if file.name.lower().endswith(".pdf"):

        reader = PdfReader(file)

        text = ""

        for page in reader.pages:

            text += (page.extract_text() or "") + " "

        return text

    return file.getvalue().decode(
        "utf-8",
        errors="replace"
    )




def clean_text(text):

    text = text.lower()

    text = re.sub(
        r"[^a-z0-9+#.\s]",
        " ",
        text
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()




def extract_keywords(text):

    words = re.findall(
        r"\b[a-z][a-z0-9+#.-]*\b",
        text.lower()
    )

    return {
        word for word in words
        if word not in ENGLISH_STOP_WORDS
        and len(word) > 1
    }



def find_skills(text):

    text = clean_text(text)

    found = []

    for skill in TECH_SKILLS:

        pattern = (
            r"(?<![a-z0-9+#])"
            + re.escape(skill)
            + r"(?![a-z0-9+#])"
        )

        if re.search(pattern, text):

            found.append(skill)

    return sorted(set(found))




def analyze_resume(resume, job_description):

    resume_clean = clean_text(resume)

    jd_clean = clean_text(job_description)

    resume_keywords = extract_keywords(
        resume_clean
    )

    jd_keywords = extract_keywords(
        jd_clean
    )

    if not jd_keywords:

        return None

    matched_keywords = (
        resume_keywords.intersection(jd_keywords)
    )

    missing_keywords = (
        jd_keywords - resume_keywords
    )

    score = round(
        len(matched_keywords)
        / len(jd_keywords) * 100,
        2
    )

    if score >= 70:

        category = "Strong Match"

    elif score >= 40:

        category = "Medium Match"

    else:

        category = "Low Match"

    resume_skills = find_skills(resume)

    jd_skills = find_skills(job_description)

    matched_skills = sorted(
        set(resume_skills).intersection(jd_skills)
    )

    missing_skills = sorted(
        set(jd_skills) - set(resume_skills)
    )

    return {
        "score": score,
        "category": category,
        "matched_keywords": sorted(matched_keywords),
        "missing_keywords": sorted(missing_keywords),
        "resume_skills": resume_skills,
        "jd_skills": jd_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }




resume_file = st.file_uploader(
    "Upload Your Resume",
    type=["pdf", "txt"]
)




job_description = st.text_area(
    "Paste Job Description",
    height=250,
    placeholder="Paste the job description here..."
)




if st.button(
    "Analyze Resume",
    type="primary"
):

    if not resume_file or not job_description.strip():

        st.error(
            "Please upload a resume and enter a job description."
        )

    else:

        try:

            resume_text = extract_resume(
                resume_file
            )

            if not resume_text.strip():

                st.error(
                    "No readable text found in the resume."
                )

            else:

                result = analyze_resume(
                    resume_text,
                    job_description
                )

                if result is None:

                    st.error(
                        "Please enter a valid job description."
                    )

                else:

                    st.divider()

                    st.subheader(
                        "Resume Analysis Results"
                    )

                    col1, col2 = st.columns(2)

                    with col1:

                        st.metric(
                            "ATS Compatibility Score",
                            f"{result['score']}%"
                        )

                    with col2:

                        st.metric(
                            "Resume Category",
                            result["category"]
                        )

                    st.progress(
                        min(int(result["score"]), 100)
                    )

                    # Skill analysis

                    st.subheader(
                        "Technical Skill Analysis"
                    )

                    col1, col2 = st.columns(2)

                    with col1:

                        st.success("Matched Skills")

                        st.write(
                            ", ".join(
                                result["matched_skills"]
                            ) or "No matched skills"
                        )

                    with col2:

                        st.warning("Missing Skills")

                        st.write(
                            ", ".join(
                                result["missing_skills"]
                            ) or "No missing listed skills"
                        )

                    # Keyword analysis

                    st.subheader(
                        "Keyword Analysis"
                    )

                    col1, col2 = st.columns(2)

                    with col1:

                        st.write("Matched Keywords")

                        st.write(
                            ", ".join(
                                result["matched_keywords"]
                            )
                        )

                    with col2:

                        st.write("Missing Keywords")

                        st.write(
                            ", ".join(
                                result["missing_keywords"]
                            )
                        )

                    

                    st.subheader(
                        "Skills Found in Resume"
                    )

                    st.write(
                        ", ".join(
                            result["resume_skills"]
                        ) or "No listed technical skills found"
                    )

                    

                    report = pd.DataFrame([
                        {
                            "Metric": "ATS Score",
                            "Result": f"{result['score']}%"
                        },
                        {
                            "Metric": "Category",
                            "Result": result["category"]
                        },
                        {
                            "Metric": "Matched Skills",
                            "Result": ", ".join(
                                result["matched_skills"]
                            )
                        },
                        {
                            "Metric": "Missing Skills",
                            "Result": ", ".join(
                                result["missing_skills"]
                            )
                        },
                        {
                            "Metric": "Matched Keywords",
                            "Result": ", ".join(
                                result["matched_keywords"]
                            )
                        },
                        {
                            "Metric": "Missing Keywords",
                            "Result": ", ".join(
                                result["missing_keywords"]
                            )
                        }
                    ])

                    csv_data = report.to_csv(
                        index=False
                    ).encode("utf-8")

                    st.download_button(
                        label="Download Analysis Report",
                        data=csv_data,
                        file_name="resume_analysis.csv",
                        mime="text/csv"
                    )

        except Exception as error:

            st.error(
                f"Something went wrong: {error}"
            )



st.divider()

st.caption(
    "Developed using Python, Streamlit, "
    "Pandas, PyPDF and Scikit-learn."
)

st.caption(
    "Note: This is a keyword-based compatibility "
    "estimate, not a commercial ATS ranking."
)