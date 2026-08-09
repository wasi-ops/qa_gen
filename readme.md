# QA Gen — AI-Powered Question & Answer Generator

> An end-to-end Generative AI application that transforms PDF documents into context-aware practice questions and answers using LLMs, embeddings, vector search, and Retrieval-Augmented Generation (RAG).

## Overview

QA Gen is a Generative AI application designed to automatically convert technical documentation and learning material into a structured set of questions and answers.

The application accepts a PDF document, extracts and processes its content, generates context-aware questions using an LLM, creates vector embeddings of the document, retrieves relevant context for each generated question, and produces grounded answers using a Retrieval-Augmented Generation (RAG) pipeline.

The application is exposed through a FastAPI backend with a web interface for uploading documents and generating the final question-and-answer dataset.

## Problem

Preparing practice questions manually from large technical documents is time-consuming and often inconsistent.

QA Gen automates this process by combining:

* Document processing
* LLM-based question generation
* Prompt engineering
* Token-aware text chunking
* Text embeddings
* Vector similarity search
* Retrieval-Augmented Generation
* FastAPI backend development

The result is a reusable pipeline for converting unstructured learning material into structured Q&A data.

## Key Features

* 📄 Upload PDF learning material
* 🔍 Extract text from PDF documents
* ✂️ Token-aware document chunking
* 🤖 LLM-based question generation
* 🔄 Iterative question refinement across document chunks
* 🧠 Semantic embeddings for document chunks
* ⚡ FAISS vector similarity search
* 🔎 Context retrieval for generated questions
* 💬 LLM-based answer generation
* 🌐 FastAPI backend
* 📊 Export generated questions and answers to CSV
* 🔐 Environment-variable based API configuration

## System Architecture

```text
                    ┌──────────────────────┐
                    │     PDF Document     │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │     PyPDFLoader      │
                    │   Document Parsing    │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │    Text Processing    │
                    │   Token-based Split   │
                    └──────────┬───────────┘
                               │
                ┌──────────────┴──────────────┐
                │                             │
                ▼                             ▼
      ┌──────────────────┐          ┌──────────────────┐
      │ Question Chunks  │          │  Answer Chunks   │
      │ Larger Context   │          │ Smaller Context  │
      └────────┬─────────┘          └────────┬─────────┘
               │                             │
               ▼                             ▼
      ┌──────────────────┐          ┌──────────────────┐
      │ Question LLM     │          │    Embeddings    │
      │ + Prompt         │          │                  │
      └────────┬─────────┘          └────────┬─────────┘
               │                             │
               ▼                             ▼
      ┌──────────────────┐          ┌──────────────────┐
      │ Refine Chain     │          │      FAISS       │
      │ Question Set     │          │  Vector Store    │
      └────────┬─────────┘          └────────┬─────────┘
               │                             │
               │                             ▼
               │                    ┌──────────────────┐
               │                    │    Retriever     │
               │                    └────────┬─────────┘
               │                             │
               └──────────────┬──────────────┘
                              ▼
                    ┌──────────────────────┐
                    │   Generated Q&A      │
                    │       Dataset        │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │      CSV Output      │
                    └──────────────────────┘
```

## How It Works

### 1. PDF ingestion

The application receives a PDF through the FastAPI upload endpoint.

The document is loaded using `PyPDFLoader` and its page contents are extracted.

### 2. Document chunking

The extracted text is divided into manageable token-based chunks.

Two levels of chunking are used:

* Larger chunks for question generation
* Smaller chunks for answer retrieval

This allows the question-generation stage to retain broader context while the retrieval stage can search for more focused pieces of information.

### 3. Question generation

The question-generation pipeline uses an LLM with custom prompts.

The initial prompt generates questions from the document context.

A refinement prompt then processes additional chunks and either improves existing questions or adds new questions when useful.

This creates an iterative question-generation process instead of treating every chunk independently.

### 4. Embedding generation

The answer-generation chunks are converted into numerical vector representations using an embedding model.

These vectors represent the semantic meaning of the document chunks.

### 5. Vector storage

The generated embeddings are stored in a FAISS vector index.

FAISS allows the application to efficiently perform similarity-based retrieval over the document chunks.

### 6. Retrieval-Augmented Generation

For every generated question:

```text
Question
   ↓
Retriever
   ↓
Relevant document chunks
   ↓
Context
   ↓
LLM
   ↓
Answer
```

The LLM receives retrieved document context rather than relying only on its pretrained knowledge.

This reduces the dependence on the model's internal knowledge and allows answers to be grounded in the uploaded document.

### 7. Output generation

The generated questions and answers are written to a CSV file:

```text
Question, Answer
```

This allows the generated material to be reused for studying, assessment preparation, or further processing.

## Technology Stack

### Backend

* Python
* FastAPI
* Uvicorn
* Jinja2

### Generative AI

* Large Language Models
* Prompt Engineering
* LangChain
* OpenAI-compatible APIs

### Document Processing

* PyPDF
* LangChain document loaders
* Token-based text splitting

### Retrieval

* Text Embeddings
* FAISS
* Vector Similarity Search
* Retrieval-Augmented Generation (RAG)

### Development

* Conda
* pip
* Git
* GitHub
* Environment variables using `.env`

## Project Structure

```text
qa_gen/
│
├── src/
│   ├── __init__.py
│   ├── helper.py
│   └── prompt.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── docs/
│   └── output/
│
├── data/
├── research/
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/wasi-ops/qa_gen.git
cd qa_gen
```

### 2. Create a virtual environment

Using Conda:

```bash
conda create -n qa_gen python=3.10 -y
conda activate qa_gen
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root:

```env
OPENROUTER_API_KEY=your_api_key_here
```

Do not commit `.env` to GitHub.

## Running the Application

Start the FastAPI server:

```bash
python app.py
```

The application runs on:

```text
http://localhost:8080
```

Alternatively:

```bash
uvicorn app:app --host 0.0.0.0 --port 8080 --reload
```

## API Flow

### Upload Document

```http
POST /upload
```

Uploads the PDF and stores it for processing.

### Analyze Document

```http
POST /analyze
```

Processes the uploaded document and generates the Q&A dataset.

### Home Page

```http
GET /
```

Serves the web interface.

## Example Workflow

```text
Upload technical PDF
        ↓
Extract document text
        ↓
Split into token-aware chunks
        ↓
Generate practice questions
        ↓
Refine questions using additional context
        ↓
Create embeddings
        ↓
Build FAISS index
        ↓
Retrieve relevant chunks
        ↓
Generate grounded answers
        ↓
Export Q&A to CSV
```

## Engineering Decisions

### Why different chunk sizes?

Question generation benefits from broader context because the model needs enough information to identify important concepts and create meaningful questions.

Answer generation benefits from smaller chunks because retrieval can identify more focused pieces of information relevant to a specific question.

### Why embeddings?

Keyword matching can fail when two pieces of text use different words but express similar meanings.

Embeddings represent semantic information numerically, allowing the system to retrieve conceptually relevant content.

### Why FAISS?

FAISS provides efficient similarity search over high-dimensional vectors and is lightweight enough for a local RAG application.

### Why RAG?

A standalone LLM may generate answers using its pretrained knowledge.

RAG instead retrieves relevant information from the uploaded document and supplies it to the LLM as context.

This makes the generated answers more document-aware and reduces unsupported responses.

## Limitations

The current implementation is intended primarily as a learning and prototype system.

Current limitations include:

* Synchronous document analysis
* Local FAISS storage
* Single output CSV workflow
* Limited upload validation
* Limited error handling
* No persistent database
* No authentication
* No automated evaluation of generated answers
* No production monitoring
* No background job processing

## Future Improvements

Planned improvements include:

* [ ] Improve document upload validation
* [ ] Generate unique document/job IDs
* [ ] Add persistent vector storage
* [ ] Add configurable retrieval parameters such as `top_k`
* [ ] Improve prompt templates
* [ ] Add structured LLM outputs
* [ ] Add RAG evaluation
* [ ] Measure retrieval relevance
* [ ] Measure answer faithfulness
* [ ] Add response latency and token-usage tracking
* [ ] Add logging and exception handling
* [ ] Move long-running processing to background workers
* [ ] Add Docker support
* [ ] Add automated tests
* [ ] Add CI/CD
* [ ] Improve frontend experience

## Learning Outcomes

This project provided hands-on experience with:

* LLM API integration
* Prompt engineering
* LangChain abstractions
* Document loaders
* Token-based text splitting
* Embeddings
* Vector databases / vector indexes
* Semantic retrieval
* Retrieval-Augmented Generation
* FastAPI
* Asynchronous file handling
* Environment management
* Dependency management
* Git and GitHub
* Designing an end-to-end GenAI pipeline

## Author

**Wasi Ahmed**

AI & Data Science Student | Generative AI | LLM Applications | AI Engineering

GitHub: https://github.com/wasi-ops

## License

This project is intended for educational and portfolio purposes.
### How to run?

1. Create an environment

```bash
conda create -n interview python=3.10 -y


conda activate interview

```

2. install requirements

```bash
pip install -r requirements.txt
```
