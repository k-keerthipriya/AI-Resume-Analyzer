
# AI-Powered Job Recommendation & Resume Analyzer

A Python-based application that analyzes resumes, extracts technical skills, and recommends suitable job roles based on resume content and required skills.

## Features

- Upload PDF, DOCX, or TXT resumes.
- Extract readable text from uploaded resumes.
- Identify technical and professional skills.
- Compare resumes with sample job descriptions.
- Calculate keyword-based text similarity scores.
- Rank job roles based on matching scores.
- Display matching skills and missing skills.
- Interactive Streamlit dashboard.

## Tech Stack

- Python
- Streamlit
- Pandas
- Regular Expressions
- PyPDF
- python-docx

## Project Structure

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
├── LICENSE
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/k-keerthipriya/AI-Resume-Analyzer.git
cd AI-Resume-Analyzer
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

**Windows:**

```powershell
venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal.

Upload your resume to view extracted skills and recommended job roles. You can test the application using `sample_data/sample_resume.txt`.

## How It Works

1. The user uploads a resume.
2. The application extracts text from the document.
3. A predefined keyword list identifies relevant skills.
4. Resume content is compared with sample job descriptions using keyword overlap.
5. Job recommendations are ranked based on text similarity.
6. Matching skills and skills to develop are displayed.

**Note:** Match percentages are keyword-overlap indicators, not hiring probabilities.

## Testing

Run the tests using:

```bash
python -m pytest -q
```

## Limitations

- Scanned PDFs are not supported without OCR.
- Skill detection depends on predefined keywords.
- The matching algorithm uses basic keyword overlap.
- The dataset contains sample jobs, not live vacancies.
- Results are informational and should not be treated as automated hiring decisions.

## Future Improvements

- Add OCR support for scanned resumes.
- Improve matching using NLP and semantic embeddings.
- Integrate verified job listing APIs.
- Generate downloadable resume analysis reports.
- Expand the technical skills database.

## License

This project is licensed under the MIT License.

