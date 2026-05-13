# 🎯 SemanticMatch — AI-Powered Resume Screener

> Match resumes to job descriptions using semantic understanding — not just keyword overlap.

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32-red?logo=streamlit)
![HuggingFace](https://img.shields.io/badge/HuggingFace-sentence--transformers-yellow?logo=huggingface)
![License](https://img.shields.io/badge/License-MIT-green)
![CPU Friendly](https://img.shields.io/badge/GPU-Not%20Required-brightgreen)

---

## 📌 Problem Statement

HR teams at growing companies screen hundreds of resumes per role — manually. Traditional keyword-based filters miss strong candidates who use different terminology and flag weak ones who game the system with buzzwords.

**SemanticMatch** solves this by using sentence-level embeddings to measure *meaning*, not just word overlap. A resume that says "built REST APIs with FastAPI" is correctly identified as relevant to a JD asking for "backend web service development experience" — because the semantics align, even if the exact words don't.

---

## ✨ Features

- 📄 **Paste or upload** — accepts plain text, PDF, or DOCX for both JD and resume
- 🧠 **Semantic scoring** — cosine similarity over sentence embeddings, not TF-IDF
- 📊 **Match percentage** with a color-coded verdict (Excellent / Good / Partial / Poor)
- 🔑 **Keyword analysis** — highlights matched and missing key terms from the JD
- 💡 **Actionable recommendation** — tells candidates exactly what to improve
- ⚡ **Fully local** — no API calls, no GPU, runs on any laptop

---

## 🏗️ Architecture

```
User Input (JD + Resume)
        │
        ▼
┌─────────────────────────────┐
│   Text Extraction Layer     │  ← utils.py (PDF/DOCX/TXT parser)
└────────────┬────────────────┘
             │
             ▼
┌─────────────────────────────┐
│   Embedding Engine          │  ← sentence-transformers/all-MiniLM-L6-v2
│   (SentenceTransformer)     │     Encodes both texts into 384-dim vectors
└────────────┬────────────────┘
             │
             ▼
┌─────────────────────────────┐
│   Similarity Computation    │  ← scikit-learn cosine_similarity
│   + Keyword Extraction      │     Simple frequency-based keyword diff
└────────────┬────────────────┘
             │
             ▼
┌─────────────────────────────┐
│   Streamlit UI              │  ← app.py (score, verdict, keywords, advice)
└─────────────────────────────┘
```

---

## 🤖 Hugging Face Model

**Model:** [`sentence-transformers/all-MiniLM-L6-v2`](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)

| Property | Detail |
|---|---|
| Size | ~80 MB |
| Embedding Dim | 384 |
| Trained on | 1B+ sentence pairs |
| GPU Required | ❌ No |
| Inference Speed | ~50ms per text on CPU |

**Why this model?**
- Best balance of speed and accuracy for semantic similarity tasks
- Specifically trained on sentence-pair tasks (NLI, STS) — exactly what resume matching needs
- Runs in under 100ms on CPU — perfect for a demo prototype
- Used widely in production RAG and semantic search systems

**Why not keyword matching (TF-IDF)?**
Keyword matching fails when candidates and JDs use synonymous but different vocabulary. Semantic embeddings capture meaning, making the scoring far more robust.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.11 |
| ML Model | `sentence-transformers/all-MiniLM-L6-v2` |
| Similarity | `scikit-learn` cosine_similarity |
| UI | Streamlit |
| File Parsing | PyPDF2, python-docx |
| Deep Learning | PyTorch (CPU) |

---

## 📁 Project Structure

```
resume-matcher/
├── app.py                     # Streamlit UI — main entry point
├── matcher.py                 # Core ML logic (embeddings + scoring)
├── utils.py                   # File parsing (PDF, DOCX, TXT)
├── requirements.txt
├── .gitignore
├── README.md
```

---

## ⚙️ Installation

### Prerequisites
- Python 3.11 ([download](https://www.python.org/downloads/release/python-3119/))
- pip

### Setup

```bash
# 1. Clone the repo
git clone https://github.com/janhaviwelekar/resume-matcher.git
cd resume-matcher

# 2. Create a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

# 3. Install dependencies
pip install -r requirements.txt
```

> ⚠️ First run downloads the model (~80MB). Internet required once — cached after that.

---

## ▶️ Running the App

```bash
streamlit run app.py
```

Opens at `http://localhost:8501` in your browser.

---

## 📋 Example Input / Output

**Job Description (input):**
```
We are looking for a Python developer with experience in machine learning,
NLP, and REST API development. Skills: Python, PyTorch, Hugging Face
transformers, FastAPI, Docker, and SQL.
```

**Resume (input):**
```
Software engineer with 3 years in Python. Built NLP pipelines using
Hugging Face and PyTorch. Deployed REST APIs using FastAPI and Docker.
Familiar with PostgreSQL.
```

**Output:**
```
Match Score    : 81.4%
Verdict        : Excellent Match ✅
Matched Terms  : python, pytorch, fastapi, docker, nlp, api
Missing Terms  : sql, transformers
Recommendation : Strong match! Consider adding SQL examples to cover gaps.
```

---

## ⚠️ Limitations

- Keyword extraction is frequency-based, not NLP-powered — future versions could use KeyBERT
- Scoring is holistic (full text at once); section-level scoring (skills vs experience) would be more granular
- Model is general-purpose; fine-tuning on HR-specific datasets would improve accuracy
- No support for multi-resume bulk scoring in v1 (planned extension)

---

## 🔭 Future Improvements

- [ ] Bulk CSV upload — score 100 resumes at once, export ranked list
- [ ] Section-aware scoring — compare "Skills" section vs JD requirements separately
- [ ] KeyBERT integration for smarter keyword extraction
- [ ] FAISS vector store — cache embeddings for instant re-scoring
- [ ] Fine-tune on HR-labeled dataset for domain-specific accuracy
- [ ] REST API wrapper (FastAPI) for integration into ATS systems

---

## 🧠 Why This Project Matters

Every tech company hires. Every HR team wastes hours on manual screening. A semantic resume matcher is one of the most immediately deployable AI tools in the enterprise — it has a clear ROI, a simple interface, and requires no infrastructure beyond a server running Python.

This prototype demonstrates that semantic search (the backbone of modern RAG systems) applies directly to real business workflows — and can be built, explained, and iterated on quickly.

---

## 👤 Author

Built as part of the Absolv Applied AI Technical Assessment.

---

