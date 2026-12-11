import re
from pathlib import Path

import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS = [
    "python", "java", "c++", "c", "javascript", "html", "css", "sql",
    "machine learning", "deep learning", "artificial intelligence", "nlp",
    "natural language processing", "pandas", "numpy", "scikit-learn",
    "tensorflow", "pytorch", "fastapi", "flask", "django", "streamlit",
    "data analysis", "data visualization", "power bi", "tableau", "excel",
    "aws", "azure", "docker", "git", "linux", "cybersecurity",
    "network security", "ethical hacking", "communication", " problem solving"
]

def extract_text(uploaded_file):
    """Extract text from TXT, PDF, or DOCX files."""
    suffix = Path(uploaded_file.name).suffix.lower()
    if suffix == ".txt":
        return uploaded_file.getvalue().decode("utf-8", errors="ignore")
    if suffix == ".pdf":
        from pypdf import PdfReader
        reader = PdfReader(uploaded_file)
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    if suffix == ".docx":
        from docx import Document
        document = Document(uploaded_file)
        return "\n".join(p.text for p in document.paragraphs)
    raise ValueError("Unsupported file type. Upload a PDF, DOCX, or TXT file.")

def extract_skills(text):
    normalized = text.lower()
    found = []
    for skill in SKILLS:
        clean_skill = skill.strip()
        if clean_skill and re.search(r"(?<!\w)" + re.escape(clean_skill) + r"(?!\w)", normalized):
            found.append(clean_skill)
    return sorted(set(found))

def calculate_match(resume_text, job_text):
    """Return a TF-IDF cosine similarity score between 0 and 100."""
    if not resume_text.strip() or not job_text.strip():
        return 0
    matrix = TfidfVectorizer(stop_words="english").fit_transform([resume_text, job_text])
    return round(float(cosine_similarity(matrix[0:1], matrix[1:2])[0][0]) * 100, 1)

def recommend_jobs(resume_text, jobs):
    resume_skills = set(extract_skills(resume_text))
    results = []
    for job in jobs.to_dict("records"):
        job_text = f"{job['title']} {job['description']} {job['required_skills']}"
        required = {s.strip().lower() for s in str(job["required_skills"]).split(",") if s.strip()}
        matched = sorted(resume_skills & required)
        missing = sorted(required - resume_skills)
        score = calculate_match(resume_text, job_text)
        results.append({
            "title": job["title"],
            "company": job["company"],
            "match": score,
            "matched": matched,
            "missing": missing,
            "description": job["description"],
        })
    return sorted(results, key=lambda item: item["match"], reverse=True)

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")
st.title("📄 AI-Powered Resume Analyzer")
st.caption("Upload your resume to discover matching roles and identify skills to improve.")

jobs_path = Path(__file__).parent / "data" / "sample_jobs.csv"
jobs_df = pd.read_csv(jobs_path)

uploaded = st.file_uploader("Upload your resume", type=["pdf", "docx", "txt"])
if uploaded:
    try:
        resume_text = extract_text(uploaded)
        if not resume_text.strip():
            st.error("No readable text found. If this is a scanned PDF, run OCR first or upload a text-based PDF.")
            st.stop()

        skills = extract_skills(resume_text)
        st.subheader("Resume analysis")
        left, right = st.columns([2, 1])
        with left:
            st.write("**Extracted skills**")
            if skills:
                st.write(", ".join(f"`{skill}`" for skill in skills))
            else:
                st.info("No skills from the built-in skill list were detected.")
        with right:
            st.metric("Skills detected", len(skills))
            st.metric("Resume words", len(resume_text.split()))

        st.divider()
        st.subheader("Recommended jobs")
        recommendations = recommend_jobs(resume_text, jobs_df)
        for item in recommendations:
            with st.container(border=True):
                col1, col2 = st.columns([3, 1])
                with col1:
                    st.markdown(f"### {item['title']}")
                    st.write(f"**{item['company']}**")
                    st.write(item["description"])
                with col2:
                    st.metric("Text match", f"{item['match']}%")
                st.write("**Matching skills:** " + (", ".join(item["matched"]) if item["matched"] else "None detected"))
                st.write("**Skills to develop:** " + (", ".join(item["missing"]) if item["missing"] else "No listed gaps"))
        st.caption("Match percentages are based on TF-IDF text similarity, not a hiring probability. Skill detection uses a simple keyword list.")
    except Exception as exc:
        st.error(f"Could not analyze this file: {exc}")
else:
    st.info("Upload a resume to begin. Try the sample resume in the `sample_data` folder.")
