# LLM-Powered Resume & Job Description Matcher

An AI-powered web application that analyzes resumes against job descriptions using Natural Language Processing, semantic similarity, FAISS vector search, and Large Language Models.

The application helps candidates evaluate resume relevance, identify skill gaps, and receive AI-generated recommendations to improve their resumes.

## 🚀 Features

- **PDF Resume Parsing:** Extracts text from uploaded PDF resumes.
- **Skill Extraction:** Identifies technical skills from resumes and job descriptions.
- **Semantic Similarity:** Uses Sentence Transformers to calculate semantic similarity between resumes and job descriptions.
- **FAISS-Based Skill Matching:** Uses vector similarity search to identify relevant matching skills.
- **Skill Gap Analysis:** Identifies matched and missing skills.
- **AI-Powered Recommendations:** Generates personalized resume improvement suggestions using Ollama and Llama 3.2.
- **Interactive Dashboard:** Displays analysis results through a Streamlit interface.
- **JSON Report Export:** Allows users to download their analysis results.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend REST API |
| Streamlit | Interactive frontend |
| Sentence Transformers | Semantic embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| FAISS | Vector similarity search |
| Ollama | Local LLM execution |
| Llama 3.2 (3B) | AI recommendations |
| Scikit-learn | Cosine similarity |
| NumPy | Numerical computations |

## 🏗️ Project Architecture

```text
LLM-Resume-Matcher/
│
├── backend/
│   ├── services/
│   │   ├── resume_parser.py
│   │   ├── skill_extractor.py
│   │   ├── matcher.py
│   │   └── ai_recommendation.py
│   │
│   ├── __init__.py
│   └── main.py
│
├── frontend/
│   └── app.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/architjain2806/llm-powered-resume-job-matcher.git

cd llm-powered-resume-job-matcher
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and Configure Ollama

Download and install Ollama from:

https://ollama.com/

Download the Llama 3.2 model:

```bash
ollama pull llama3.2:3b
```

Ensure Ollama is running locally.

### 5. Start the FastAPI Backend

```bash
python -m uvicorn backend.main:app --reload
```

Backend URL:

http://127.0.0.1:8000

API Documentation:

http://127.0.0.1:8000/docs

### 6. Start the Streamlit Frontend

Open a second terminal, activate the virtual environment, and execute:

```bash
streamlit run frontend/app.py
```

Frontend URL:

http://localhost:8501

## 🔄 Application Workflow

1. Upload a PDF resume.
2. Enter the target job description.
3. Extract resume text and identify relevant skills.
4. Generate semantic embeddings using Sentence Transformers.
5. Perform vector similarity matching using FAISS.
6. Calculate semantic similarity and skill match scores.
7. Identify matched and missing skills.
8. Generate AI-powered resume improvement recommendations using Llama 3.2.
9. Display results through the Streamlit dashboard.
10. Download the analysis report in JSON format.

## 📊 Key Components

**1. Resume Parser**

Extracts textual information from PDF resumes.

**2. Skill Extractor**

Identifies relevant skills from resume content and job descriptions.

**3. Semantic Matcher**

Uses Sentence Transformers and FAISS to compare skills through vector similarity.

**4. Skill Gap Analyzer**

Highlights missing skills and calculates the skill match score.

**5. AI Recommendation Engine**

Uses Ollama with Llama 3.2 to generate resume improvement recommendations.

## 🔮 Future Enhancements

- AI-powered resume rewriting.
- Downloadable PDF analysis reports.
- Job-role recommendation system.
- Cloud deployment.

## 👨‍💻 Author

**Archit Jain**

GitHub: https://github.com/architjain2806

---

⭐ If you find this project interesting, consider giving the repository a star!
