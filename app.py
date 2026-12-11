
import re
from pathlib import Path

import pandas as pd
import streamlit as st


SKILLS = [
    "python", "java", "c++", "c", "javascript", "html", "css", "sql",
    "machine learning", "deep learning", "artificial intelligence", "nlp",
    "natural language processing", "pandas", "numpy", "scikit-learn",
    "tensorflow", "pytorch", "fastapi", "flask", "django", "streamlit",
    "data analysis", "data visualization", "power bi", "tableau", "excel",
    "aws", "azure", "docker", "git", "linux", "cybersecurity",
    "network security", "ethical hacking", "communication",
    "problem solving"
]


def extract_text(uploaded_file):
    """Extract text from TXT, PDF, or DOCX files."""

    suffix = Path(uploaded_file.name).suffix.lower()

    if suffix == ".txt":
        return uploaded_file.getvalue().decode("utf-8", errors="ignore")

    if suffix == ".pdf":
        from pypdf import PdfReader
        reader = PdfReader(uploaded_file)
        return "\n".join(
            page.extract_text() or "" for page in reader.pages
        )

    if suffix == ".docx":
        from docx import Document
        document = Document(uploaded_file)
        return "\n".join(p.text for p in document.paragraphs)

    raise ValueError(
        "Unsupported file type. Upload PDF, DOCX, or TXT."
    )


def extract_skills(text):
    """Identify technical and professional skills."""

    normalized = text.lower()
    found = []

    for skill in SKILLS:
        clean_skill = skill.strip()

        pattern = r"(?<!\w)" + re.escape(clean_skill) + r"(?!\w)"

        if re.search(pattern, normalized):
            found.append(clean_skill)

    return sorted(set(found))


def calculate_match(resume_text, job_text):
    """Calculate keyword-based text similarity."""

    if not resume_text.strip() or not job_text.strip():
        return 0

    resume_words = set(
        re.findall(r"\b[a-zA-Z0-9+#.]+\b", resume_text.lower())
    )

    job_words = set(
        re.findall(r"\b[a-zA-Z0-9+#.]+\b", job_text.lower())
    )

    if not job_words:
        return 0

    common_words = resume_words.intersection(job_words)

    score = (len(common_words) / len(job_words)) * 100

    return round(score, 1)


def recommend_jobs(resume_text, jobs):
    """Recommend jobs based on matching resume skills."""

    resume_skills = set(extract_skills(resume_text))
    results = []

    for job in jobs.to_dict("records"):

        job_text = (
            f"{job['title']} "
            f"{job['description']} "
            f"{job['required_skills']}"
        )

        required = {
            skill.strip().lower()
            for skill in str(job["required_skills"]).split(",")
            if skill.strip()
        }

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

    return sorted(
        results,
        key=lambda item: item["match"],
        reverse=True
    )


# ---------------- STREAMLIT APPLICATION ----------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI-Powered Resume Analyzer")

st.caption(
    "Upload your resume to discover matching jobs "
    "and identify skills you can improve."
)

# Load job dataset
jobs_path = Path(__file__).parent / "data" / "sample_jobs.csv"

try:
    jobs_df = pd.read_csv(jobs_path)
except Exception as exc:
    st.error(f"Could not load job dataset: {exc}")
    st.stop()


# Resume upload
uploaded = st.file_uploader(
    "Upload your resume",
    type=["pdf", "docx", "txt"]
)


if uploaded:

    try:
        resume_text = extract_text(uploaded)

        if not resume_text.strip():
            st.error(
                "No readable text found. "
                "For scanned PDFs, OCR is required."
            )
            st.stop()

        # Extract skills
        skills = extract_skills(resume_text)

        st.subheader("Resume Analysis")

        left, right = st.columns([2, 1])

        with left:
            st.write("**Extracted Skills**")

            if skills:
                st.write(", ".join(f"`{skill}`" for skill in skills))
            else:
                st.info(
                    "No skills from the built-in skill list were detected."
                )

        with right:
            st.metric("Skills Detected", len(skills))
            st.metric("Resume Words", len(resume_text.split()))

        st.divider()

        # Job recommendations
        st.subheader("Recommended Jobs")

        recommendations = recommend_jobs(resume_text, jobs_df)

        if not recommendations:
            st.info("No job recommendations available.")

        for item in recommendations:

            with st.container(border=True):

                col1, col2 = st.columns([3, 1])

                with col1:
                    st.markdown(f"### {item['title']}")
                    st.write(f"**{item['company']}**")
                    st.write(item["description"])

                with col2:
                    st.metric(
                        "Text Match",
                        f"{item['match']}%"
                    )

                st.write(
                    "**Matching Skills:** "
                    + (
                        ", ".join(item["matched"])
                        if item["matched"]
                        else "None detected"
                    )
                )

                st.write(
                    "**Skills to Develop:** "
                    + (
                        ", ".join(item["missing"])
                        if item["missing"]
                        else "No listed skill gaps"
                    )
                )

        st.caption(
            "Match percentages are based on keyword overlap, "
            "not hiring probability. Skill detection uses "
            "a predefined keyword list."
        )

    except Exception as exc:
        st.error(f"Could not analyze this file: {exc}")

else:
    st.info(
        "Upload a resume to begin. Try the sample resume "
        "in the sample_data folder."
    )
