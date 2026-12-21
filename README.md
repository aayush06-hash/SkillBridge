# SkillBridge 2.0

### Intelligent Internship Matching & Skill Gap Analysis System

SkillBridge 2.0 is a Python-based application that analyses resumes against internship descriptions to help students understand their compatibility with different opportunities.

The application extracts skills from resumes, identifies missing requirements, and combines skill matching with traditional and semantic text similarity to calculate an overall compatibility score.

It is designed to make internship preparation more structured by highlighting existing skills and areas that may need improvement.

---

## Application Preview

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Skill Analysis
![Skill Analysis](screenshots/skill_analysis.png)

### Internship Matching
![Internship Matching](screenshots/internship_matching_1.png)

![Internship Matching](screenshots/internship_matching_2.png)

![Internship Matching](screenshots/internship_matching_3.png)

---

## Problem Statement

Students often struggle to identify internships that align with their existing technical skills. They may also find it difficult to determine which required skills are missing from their profiles.

SkillBridge addresses this problem by automating resume analysis and comparing candidate profiles against internship requirements.

---

## Features

- **Multi-Format Resume Processing:** Supports PDF resumes, including scanned PDFs, and JPG, JPEG, and PNG image uploads.
- **OCR-Based Text Extraction:** Uses Tesseract OCR and image preprocessing to extract text from scanned and image-based documents.
- **Categorized Skill Extraction:** Identifies technical skills and organizes them into categories.
- **Skill Gap Analysis:** Compares extracted resume skills with internship requirements to identify matched and missing skills.
- **TF-IDF Similarity:** Uses TF-IDF vectorization and cosine similarity to measure textual similarity.
- **Semantic Similarity:** Uses Sentence Transformers to capture contextual similarities between resume content and internship descriptions.
- **Combined Compatibility Scoring:** Integrates skill matching, TF-IDF similarity, and semantic similarity into one weighted score.
- **Internship Matching:** Compares internship descriptions and ranks opportunities based on their calculated compatibility.
- **Interactive Dashboard:** Presents resume analysis, skill gaps, and matching results through a Streamlit interface.
- **Session-Based State Management:** Preserves analysis results and internship description data while navigating between application pages.

---

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web interface |
| Scikit-learn | TF-IDF vectorization and cosine similarity |
| Sentence Transformers | Semantic text similarity |
| PyMuPDF | PDF text extraction and page rendering |
| Tesseract OCR | Optical character recognition |
| Pytesseract | Python integration with Tesseract |
| OpenCV | Image preprocessing |
| Pillow | Image processing |
| NumPy | Numerical and image operations |
| Pandas | Data handling |
| Regular Expressions | Text processing and skill extraction |
| Git & GitHub | Version control and project hosting |
| Streamlit Community Cloud | Application deployment |

---

## How It Works

1. The user uploads a resume.
2. The application extracts text from the uploaded document using PDF extraction or OCR, depending on the file.
3. Extracted text is cleaned and processed.
4. Relevant technical skills are identified and categorized.
5. The user provides an internship description.
6. The application extracts the required skills.
7. Resume skills are compared against internship requirements.
8. TF-IDF and semantic similarity are calculated.
9. The individual scores are combined into an overall compatibility score.
10. The application displays matching skills, missing skills, and compatibility results.

---

## Compatibility Scoring Methodology

SkillBridge uses a weighted heuristic scoring system combining three components:

| Component | Weight |
|---|---:|
| Skill Match | 60% |
| TF-IDF Similarity | 20% |
| Semantic Similarity | 20% |

**Combined Score = (Skill Match × 0.60) + (TF-IDF Similarity × 0.20) + (Semantic Similarity × 0.20)**

### 1. Skill Match
Measures the proportion of required skills identified in the resume that match the internship requirements.

### 2. TF-IDF Similarity
Uses TF-IDF vectorization and cosine similarity to measure similarity between resume text and internship descriptions.

### 3. Semantic Similarity
Uses the `all-MiniLM-L6-v2` Sentence Transformer model to generate text embeddings and compare contextual similarity.

**Important:** The weights are manually selected heuristic values, not statistically calibrated using recruiter decisions or hiring datasets. The resulting compatibility score is an indicative measure, not a hiring probability or proof of technical proficiency.

---

## Project Structure
```text
SkillBridge-2.0/
│
├── ui_app.py
├── app.py
├── data.py
├── requirements.txt
├── packages.txt
├── README.md
│
├── DATA/
│   ├── resumes/
│   └── job_descriptions/
│
├── SRC/
│   ├── resume_parser.py
│   ├── text_processing.py
│   ├── skill_extractor.py
│   ├── skill_gap_analyzer.py
│   ├── internship_parser.py
│   ├── matching_engine.py
│   ├── semantic_matcher.py
│   └── recommender.py
│
├── skillbridge-flux/
│
└── screenshots/
    ├── dashboard.png
    ├── skill_analysis.png
    ├── internship_matching_1.png
    ├── internship_matching_2.png
    └── internship_matching_3.png
```    

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/aayush06-hash/SkillBridge-2.0.git
```

### 2. Navigate into the project

```bash
cd SkillBridge-2.0
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

**Windows:**

```powershell
.\venv\Scripts\activate
```

### 5. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 6. Install Tesseract OCR

OCR functionality requires the Tesseract OCR engine to be installed separately.

On Windows, install Tesseract OCR and ensure its executable is accessible through your system PATH.

The project also includes `packages.txt` for the Tesseract system dependency used in Streamlit Community Cloud deployment.

### 7. Run the application

```bash
streamlit run ui_app.py
```

---

## Current Limitations

- Skill extraction relies on a predefined skill database and keyword-based identification.
- Detecting a skill in a resume does not establish the candidate's actual proficiency.
- OCR quality can vary depending on document clarity, resolution, formatting, and image quality.
- TF-IDF measures textual similarity rather than actual technical competence.
- Semantic similarity identifies contextual relationships but does not independently verify experience or expertise.
- Compatibility weights are manually selected and have not been validated against real-world hiring outcomes.
- The application does not currently evaluate professional experience or project relevance as separate scoring components.

---

## Future Development

Potential enhancements for a future release include:

- Experience-aware candidate evaluation.
- Explainable compatibility scores with supporting resume evidence.
- Better distinction between professional experience, internships, academic projects, and personal projects.
- Improved skill extraction and contextual understanding.
- Expanded skill database.
- More extensive evaluation using representative resumes and internship descriptions.

---

## Project Status

**SkillBridge 2.0 — Complete**

The current version has been developed, tested, and deployed using Streamlit Community Cloud.

Future enhancements will be developed separately as part of subsequent versions.

---

## Author

**Aayush Babaria**

Artificial Intelligence & Machine Learning Undergraduate

GitHub: https://github.com/aayush06-hash

---

*Built as a learning project exploring Python development, natural language processing, machine learning concepts, document processing, and practical application deployment.*