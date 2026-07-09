<div align="center">

# 🔥 HireForge PRO
### Neural Resume Intelligence Engine

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.136%2B-green?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Status](https://img.shields.io/badge/Status-Cloud%20Ready-success)](https://github.com/)
[![NLP](https://img.shields.io/badge/NLP-Transformers-orange)](https://huggingface.co/)
[![Groq](https://img.shields.io/badge/Groq-Cloud%20LLM-blueviolet)](https://groq.com/)

**Advanced Information Retrieval & Applied NLP System for Intelligent Recruitment Screening**

[Features](#-features) • [Architecture](#-architecture) • [Installation](#-installation) • [Usage](#-usage) • [API](#-api-documentation) • [Cloud Deployment](#-cloud-deployment)

---

![HireForge Banner](https://img.shields.io/badge/Build%20With-Python%20%7C%20FastAPI%20%7C%20NLP-informational?style=for-the-badge&logo=python)

</div>

---

## 📖 Project Overview

**HireForge PRO** is an enterprise-grade Information Retrieval (IR) and Applied NLP system designed to automate the recruitment screening process. Moving beyond basic "AI wrappers," the system intelligently parses job descriptions, semantically filters large batches of resumes, and performs deep contextual verification to determine if a candidate possesses professional-grade experience, academic exposure, or lacks a required skill.

The system guarantees **explainability** for HR professionals by exposing the exact resume bullet points used to verify a skill, alongside an AI-generated candidate verdict.

### 🎯 Core Capabilities

- 🧠 **Intelligent JD Analysis** - Extract must-have skills using Groq Cloud API
- ⚡ **Hybrid Retrieval System** - BM25 + Semantic Search for lightning-fast filtering
- 🔍 **Deep Context Verification** - Zero-Shot Classification for professional vs. academic skills
- 📊 **Explainable AI** - Full transparency with evidence-based scoring
- 🎨 **Modern Dashboard** - Cyber-corporate UI with dynamic configuration and real-time results

---

## ✨ Features

### 🚀 Phase 1: Smart Requirement Extraction
- **LLM-Powered Analysis**: Uses `openai/gpt-oss-20b` via Groq Cloud for intelligent, low-latency skill extraction
- **Structured Output**: Generates deterministic JSON arrays of technical requirements
- **Fallback Safety**: Graceful degradation if LLM fails

### 📄 Phase 2: Hybrid Document Processing
- **Multi-Format Support**: PDF, DOCX, and TXT parsing
- **Intelligent Segmentation**: Auto-separates Experience, Projects, Education, and Skills sections
- **Dual-Stage Retrieval**:
  - **BM25 (Sparse)**: High-speed keyword matching
  - **Sentence Transformers (Dense)**: Semantic similarity for contextual understanding
  - **Optimized Pipeline**: Concurrent document parsing via `asyncio.gather` for parallelized execution

### 🧠 Phase 3: Deep NLP Context Verification
- **Zero-Shot Classification**: Distinguishes between professional execution, academic learning, and missing skills
- **Batch Inference**: Runs Zero-Shot pipelines in batch mode to achieve a **5x–10x speedup** on CPU
- **Evidence Scouting**: Identifies specific bullet points supporting each skill
- **Power Verb Detection**: Recognizes action verbs indicating hands-on experience
- **Confidence Scoring**: Quantifies verification certainty

### 📊 Phase 4: Intelligent Scoring & Presentation
- **Weighted Scoring**: 30% retrieval relevance + 70% NLP verification
- **AI Verdict Generation**: Concurrent 2-sentence summaries of strengths and weaknesses using Groq
- **Interactive Dashboard**: Real-time candidate ranking and API endpoint toggle (Legacy vs. Optimized)
- **Evidence Display**: Shows exact text used for verification

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     USER INTERFACE                           │
│              (HTML5 / CSS3 / JavaScript)                     │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                    FASTAPI BACKEND                            │
│              (Asynchronous REST API)                          │
└──────────────────────────┬──────────────────────────────────┘
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
        ▼                  ▼                  ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│   PHASE 1    │  │   PHASE 2    │  │   PHASE 3    │
│  JD Extract  │  │  Hybrid      │  │  Deep NLP    │
│  (Groq Cloud)│  │  Retrieval   │  │  Verification│
└──────────────┘  └──────────────┘  └──────────────┘
        │                  │                  │
        │                  │                  │
        ▼                  ▼                  ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│ gpt-oss-20b  │  │  BM25 +      │  │  Zero-Shot   │
│ (Reasoning)  │  │  Sentence    │  │  Classifier  │
│              │  │  Transformers │  │  (NLI)       │
└──────────────┘  └──────────────┘  └──────────────┘
```

---

## 🛠️ Tech Stack

### 🤖 AI & Natural Language Processing
| Technology | Purpose |
|------------|---------|
| **Groq Cloud** | Ultra-low latency reasoning LLM for JD extraction and AI verdicts |
| **Hugging Face Transformers** | Zero-Shot Classification pipeline (`nli-distilroberta-base-v2`) |
| **Sentence Transformers** | Semantic embeddings (`all-MiniLM-L6-v2`) |
| **rank_bm25** | High-speed keyword retrieval algorithm |

### ⚙️ Backend Engineering
| Technology | Purpose |
|------------|---------|
| **FastAPI** | High-performance async web framework |
| **python-dotenv** | Environment configuration management |
| **Pydantic** | Data validation and serialization |
| **PyPDF2** | PDF text extraction |
| **python-docx** | DOCX document parsing |
| **NumPy** | Matrix operations and scoring |

---

## 📦 Installation

### Prerequisites
- **Python 3.8+**
- **Groq API Key** (obtainable from [Groq Console](https://console.groq.com/))
- **pip** or **uv** package manager

### Step 1: Clone the Repository
```bash
git clone https://github.com/Kalyan9639/HireForge-Pro.git
cd HireForge-Pro
```

### Step 2: Create Environment Configurations
Create a `.env` file in the root directory:
```env
GROQ_API_KEY="your_groq_api_key_here"
GROQ_MODEL_NAME="openai/gpt-oss-20b"
```

### Step 3: Create Virtual Environment
```bash
# Using venv
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Or using uv (faster)
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### Step 4: Install Dependencies
```bash
# Using pip
pip install -r requirements.txt

# Or using uv (recommended)
uv pip install -r requirements.txt
```

---

## 🚀 Usage

### Starting the Server
```bash
# Start backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Accessing the Application
- **Web Interface**: Double-click `index.html` to open it in your browser. Configure the API Base URL to point to your backend by clicking the `NEURAL CORE ACTIVE` badge in the top right.
- **API Documentation**: `http://localhost:8000/docs` (Swagger UI)

---

## 📡 API Documentation

### Fast Endpoints

#### 1. Screen Resumes (Optimized Pipeline)
```http
POST /process-multiple-fast
Content-Type: multipart/form-data

job_description: "JD text..."
files: [file1.pdf, file2.docx, ...]
```

#### 2. Hybrid Search (Optimized Retrieval)
```http
POST /hybrid-search-fast
Content-Type: multipart/form-data

query: "Python FastAPI developer"
files: [file1.pdf, file2.docx, ...]
```

---

## ☁️ Cloud Deployment (Google Cloud Run)

This service is optimized for serverless deployments on Google Cloud Run. Models are pre-cached in the Docker image during the build stage to prevent runtime cold-start latencies.

### Build and Deploy via Browser (Safe & Serverless)
1. Push this code to a **private** GitHub repository.
2. Go to [GCP Console](https://console.cloud.google.com/) and navigate to **Cloud Run**.
3. Click **Create Service**.
4. Select **"Continuously deploy new revisions from a source repository"** and choose your GitHub repo.
5. In *Auto-scaling*, set **Minimum number of instances to 0** and select **"CPU is only allocated during request processing"** to prevent billing when idle.
6. Under *Container -> Variables & Secrets*, define:
   * `GROQ_API_KEY`: `<your_groq_api_key>`
   * `GROQ_MODEL_NAME`: `openai/gpt-oss-20b`
7. Click **Create**. Copy the generated URL and paste it into the `index.html` settings badge to connect.

---

<div align="center">

**Built with ❤️ by the HireForge Team**

[⬆ Back to Top](#-hireforge-pro)

</div>
