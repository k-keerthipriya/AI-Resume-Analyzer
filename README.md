# AI-Powered Job Recommendation & Resume Analyzer

A beginner-friendly Python application that extracts skills from a resume, compares the resume with sample job descriptions, and highlights matching and missing skills.

## Features

- Upload PDF, DOCX, or TXT resumes.
- Extract readable text from the uploaded file.
- Detect skills using a configurable keyword list.
- Compare resume text with job descriptions using TF-IDF and cosine similarity.
- Rank sample roles by text similarity.
- Show matching skills and skills to develop.
- Interactive Streamlit dashboard.

## Tech stack

- Python
- Streamlit
- Scikit-learn (TF-IDF and cosine similarity)
- Pandas
- PyPDF
- python-docx

## Project structure

```text
AI-Resume-Analyzer/
├── app.py
├── data/
│   └── sample_jobs.csv
├── sample_data/
│   └── sample_resume.txt
├── tests/
│   └── test_analyzer.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Run locally

1. Install Python 3.10 or later.
2. Clone this repository:

   ```bash
   git clone https://github.com/k-keerthipriya/AI-Resume-Analyzer.git
   cd AI-Resume-Analyzer
   ```

3. Create and activate a virtual environment (recommended):

   **Windows**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the app:

   ```bash
   streamlit run app.py
   ```

6. Open the local URL shown in your terminal and upload a resume. You can test with `sample_data/sample_resume.txt`.

## Run tests

```bash
pytest -q
```

## How matching works

The application converts resume and job-description text into TF-IDF vectors and calculates cosine similarity. The resulting percentage is a text similarity indicator, not a probability of getting hired or an assessment of candidate quality.

Skills are identified using a small keyword list in `app.py`. Add or remove terms in `SKILLS` to customize the analyzer. The sample job dataset can be edited in `data/sample_jobs.csv`.

## Limitations

- Scanned/image-only PDFs are not OCR-processed.
- Skill detection is keyword-based and may miss synonyms or context.
- The included jobs are sample data, not live vacancies.
- Results are informational and should not be used as an automated hiring decision.

## Future improvements

- Add OCR for scanned resumes.
- Use semantic embeddings for better matching.
- Connect verified job listing sources.
- Add resume feedback and downloadable reports.

## License

This project is available under the MIT License.
