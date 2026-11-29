# RAG-Based Clinical Decision Support System (CDSS)

## Project Overview

The RAG-Based Clinical Decision Support System is an AI-powered academic research application designed to make medical guideline information easier to access, understand and verify.

The system uses Retrieval-Augmented Generation (RAG) to retrieve relevant medical evidence from trusted WHO and NICE guidelines before generating responses using a Large Language Model (LLM).

The project combines artificial intelligence, natural language processing, semantic search, backend development, database management and modern frontend technologies into a complete research platform.

## Objectives

- Develop an evidence-grounded medical research assistant.
- Reduce the risk of AI hallucinations using RAG.
- Retrieve relevant information from trusted medical documents.
- Provide transparent answers with source citations.
- Enable structured synthetic clinical case research.
- Analyse retrieval behaviour and system performance.

## Key Features

### Clinical AI Research Platform

- Interactive Clinical Copilot
- Evidence-grounded medical question answering
- Medical PDF upload and indexing
- Semantic evidence retrieval
- Clickable source citations
- Original PDF page verification
- Structured synthetic clinical case workspace
- Case completeness validation
- Evidence Explorer
- Persistent query history
- CSV export
- System health monitoring
- Light and dark mode

### Clinical AI Research Lab

- Research overview dashboard
- Medical document analytics
- RAG Playground
- Evidence Inspector
- Performance Analytics
- RAG Evaluation Framework
- Historical benchmark comparison
- Top-k configuration analysis
- Category-wise retrieval analytics
- Citation and evidence-grounding assessment
- Document evidence coverage

## System Architecture

The application consists of two frontend interfaces connected to a shared FastAPI backend.

- React and TypeScript provide the clinical research interface.
- Streamlit provides the research and evaluation interface.
- Sentence Transformers generate semantic embeddings.
- NumPy performs vector-based similarity search.
- Groq provides access to the pretrained GPT-OSS-120B language model.
- SQLite stores research queries and evaluation records.

The system uses a modular architecture to improve maintainability, scalability and separation of responsibilities.

## Project Methodology

The project follows a Retrieval-Augmented Generation approach consisting of two main stages.

### Stage 1: Medical Knowledge Base Preparation

1. Collect medical guidelines from WHO and NICE.
2. Extract PDF text using PyMuPDF.
3. Divide extracted text into smaller overlapping chunks.
4. Generate 384-dimensional embeddings using all-MiniLM-L6-v2.
5. Store embeddings using NumPy.
6. Preserve document names, page numbers and passage information using JSON metadata.

### Stage 2: Question Answering

1. Accept a medical research question.
2. Validate the input through FastAPI.
3. Convert the question into a numerical embedding.
4. Calculate cosine similarity against stored document embeddings.
5. Retrieve the top-k highest-ranked evidence chunks.
6. Filter evidence using a minimum similarity threshold.
7. Construct an evidence-grounded prompt.
8. Generate a response using the Groq-hosted language model.
9. Display the generated answer with source citations.
10. Store the research record in SQLite.

## Algorithms and Approaches

| Algorithm / Approach | Application |
|---|---|
| Retrieval-Augmented Generation | Evidence-grounded answer generation |
| Overlapping Text Chunking | Dividing medical documents into searchable passages |
| Transformer-Based Embeddings | Numerical representation of semantic meaning |
| Cosine Similarity | Measuring similarity between question and document vectors |
| Top-k Retrieval | Selecting the highest-ranked evidence passages |
| Similarity Threshold Filtering | Filtering low-similarity passages |
| Prompt Engineering | Encouraging evidence-based responses |
| Ground-Truth Evaluation | Assessing retrieval relevance using reviewed reference labels |

The project integrates pretrained models rather than training a new disease prediction or classification model.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python, TypeScript, JavaScript |
| Frontend | React, Tailwind CSS, Vite |
| Backend | FastAPI, Pydantic, Uvicorn |
| Artificial Intelligence | Retrieval-Augmented Generation, LLMs |
| Embedding Model | sentence-transformers/all-MiniLM-L6-v2 |
| Language Model | openai/gpt-oss-120b |
| LLM Provider | Groq |
| PDF Processing | PyMuPDF |
| Vector Storage | NumPy, JSON |
| Database | SQLite |
| Research Dashboard | Streamlit |
| Data Analytics | Pandas, Plotly |
| Software Testing | Pytest |
| Version Control | Git, GitHub |
| Development Environment | Visual Studio Code |

## Medical Knowledge Base

The current knowledge base contains publicly available hypertension guidelines.

| Source | Indexed Pages | Evidence Chunks |
|---|---:|---:|
| WHO | 58 | 202 |
| NICE | 57 | 130 |
| **Total** | **115** | **332** |

### Medical References

- WHO: Guideline for the Pharmacological Treatment of Hypertension in Adults — https://www.who.int/publications/i/item/9789240033986
- NICE: Hypertension in Adults — Diagnosis and Management (NG136) — https://www.nice.org.uk/guidance/ng136

## Hallucination Mitigation

The system incorporates several mechanisms intended to reduce hallucination risk:

- Retrieval from selected medical guidelines.
- Semantic similarity-based evidence retrieval.
- Configurable top-k retrieval.
- Minimum similarity threshold of 0.35.
- Evidence-grounded prompt engineering.
- Insufficient-evidence handling.
- Source citations and original PDF references.
- Citation validity assessment.
- Human evidence-grounding review.

These mechanisms improve traceability and encourage evidence-grounded responses but do not guarantee factual or clinical accuracy.

## Testing and Observed Results

| Evaluation Parameter | Observed Result |
|---|---|
| Indexed medical documents | 2 |
| Indexed document-pages | 115 |
| Evidence chunks | 332 |
| Embedding dimensions | 384 |
| RAG evaluation software tests | 19/19 passed |
| Research dashboard software tests | 11/11 passed |
| Advanced analytics software tests | 21/21 passed |
| Total selected automated tests | 51/51 passed |
| API connectivity checks | 7/7 passed |
| React production build | Successful |
| Recorded demonstration response latency | 3.38 seconds |
| Recorded retrieval-only diagnostic latency | 34.07 milliseconds |
| Retrieved passages in demonstration | 10 |
| Highest similarity in demonstration | 0.8377 |

### Testing Observations

- Specific medical questions retrieved more relevant evidence than broadly worded questions.
- Generated responses could be traced to retrieved medical passages.
- Research queries were successfully stored and retrieved from SQLite.
- The frontend and backend communicated successfully through REST APIs.
- The language model occasionally produced overgeneralized statements, demonstrating the importance of human verification.

The software test pass rate does not represent clinical or AI accuracy. Formal ground-truth retrieval benchmarking and comparative hallucination measurement remain pending.

## Project Structure

The repository is organized into the following major directories:

- **backend/** — RAG pipeline, FastAPI services, database operations and evaluation modules.
- **frontend/** — React and TypeScript clinical research application.
- **research_dashboard/** — Streamlit research and analytics application.
- **data/raw/** — Medical PDF documents.
- **data/processed/** — Extracted medical text.
- **data/chunks/** — Processed evidence chunks.
- **data/embeddings/** — Vector embeddings and metadata.
- **database/** — Local SQLite databases.
- **evaluation/** — Candidate evaluation dataset.
- **tests/** — Backend and evaluation software tests.
- **scripts/** — Project audit and backup scripts.

## Installation and Setup

### Prerequisites

- Python 3.12
- Node.js and npm
- Git
- Groq API key
- Internet connection for hosted LLM generation and initial model downloads

### Clone the Repository

    git clone https://github.com/78muskan/CDSS-clinical.git
    cd CDSS-clinical

### Create a Python Virtual Environment

    python -m venv .venv

Activate the virtual environment on Windows:

    .\.venv\Scripts\Activate.ps1

### Install Python Dependencies

    python -m pip install --upgrade pip
    pip install -r requirements.txt
    pip install -r research_dashboard/requirements.txt

### Configure Environment Variables

Create a .env file in the project root and configure your Groq API key:

    GROQ_API_KEY=your_groq_api_key

Never commit API keys or private database files to GitHub.

### Prepare the Medical Knowledge Base

If the vector index is unavailable, place the required public medical PDFs inside data/raw/ and execute:

    python -m backend.ingest
    python -m backend.chunking
    python -m backend.embeddings

### Start the FastAPI Backend

    python -m uvicorn backend.document_app:app --host 127.0.0.1 --port 8000 --workers 1

Backend documentation: http://127.0.0.1:8000/docs

### Start the React Frontend

Open a separate terminal:

    cd frontend
    npm install
    npm run dev

Clinical research application: http://127.0.0.1:5173

### Start the Streamlit Research Dashboard

Open another terminal from the project root:

    cd research_dashboard
    ..\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501

Research dashboard: http://127.0.0.1:8501

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Check backend and index availability |
| POST | /ask | Generate a research response |
| GET | /stats | Retrieve application statistics |
| GET | /documents | Retrieve indexed document information |
| GET | /history | Retrieve saved research queries |
| POST | /feedback | Submit response feedback |
| GET | /document-manager | Access document management information |
| GET | /evaluation/dataset | Retrieve evaluation dataset status |
| POST | /evaluation/retrieve | Perform retrieval-only testing |
| POST | /evaluation/benchmark | Execute a labelled retrieval benchmark |
| GET | /evaluation/runs | Retrieve saved evaluation experiments |

## Sample Research Question

How is hypertension confirmed using ambulatory blood pressure monitoring (ABPM) and home blood pressure monitoring (HBPM) according to NICE guidelines?

Recommended demonstration configuration: Top-k = 10.

This configuration was used in a successful demonstration and is not a formally optimized clinical retrieval setting.

## Running Software Tests

Execute the backend evaluation tests from the project root:

    python -m pytest tests/test_evaluation.py -v

Execute the research dashboard tests:

    cd research_dashboard
    ..\.venv\Scripts\python.exe -m pytest tests -v

Build the React frontend:

    cd frontend
    npm run build

Run the frontend build command from the project root or navigate to the correct frontend directory first.

## Limitations

- The current knowledge base primarily focuses on hypertension.
- Retrieval quality depends on question phrasing and available medical evidence.
- AI-generated responses may contain unsupported or overgeneralized statements.
- Hosted language model generation requires internet connectivity.
- Formal clinical validation has not been conducted.
- The ground-truth retrieval accuracy benchmark remains incomplete.
- The application is designed for local academic research rather than production healthcare deployment.

## Future Scope

- Expand the medical knowledge base to additional clinical domains.
- Complete independently reviewed retrieval evaluation.
- Improve retrieval relevance and factual grounding.
- Conduct comparative hallucination analysis.
- Introduce stronger authentication and privacy safeguards before any production deployment.
- Obtain independent clinical expert validation.

## Conclusion

This project demonstrates how Retrieval-Augmented Generation can integrate trusted medical guidelines with large language models to provide traceable, evidence-informed research responses.

It provides practical experience in artificial intelligence, natural language processing, semantic retrieval, API development, frontend engineering, database management and software testing.

## Medical Disclaimer

This application is an academic research prototype. It is not a clinically validated medical device and must not be used for autonomous diagnosis, treatment, medication prescription or emergency assessment.

Do not submit identifiable patient information or confidential medical records. All generated responses require verification against original medical guidelines and qualified clinical judgment.

## Author

**Muskan Sahani**

B.Tech — Computer Science and Engineering (Artificial Intelligence and Machine Learning)

Dev Bhoomi Uttarakhand University

Final Year Major Project

GitHub: https://github.com/78muskan

## Project Version

v1.0.1 — Academic Research Prototype
