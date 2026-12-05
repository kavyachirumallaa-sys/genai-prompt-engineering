# Generative AI & Semantic Search with Python

A collection of practical Generative AI projects exploring prompt engineering, LLM integration, document summarization, text embeddings, vector databases and semantic search using Python.

## Projects

| Project | Description | Status |
|---|---|---|
| Gemini Chatbot | Conversational AI with CLI and Streamlit interfaces | Deployed |
| Document Summarizer | AI-powered summarization of TXT and PDF documents | Implemented; live generation testing pending |
| Semantic Search | Document retrieval using embeddings and ChromaDB | Implemented and locally tested |

## 1. Gemini Chatbot

A conversational AI application built using Google's Gemini API.

### Features

- Prompt engineering and model parameter experimentation
- Conversation history management
- CLI and Streamlit interfaces
- System instructions
- Streaming responses
- API error handling and retry experiments
- Structured JSON output and Pydantic validation
- Secure API key configuration

**Live Demo:** [Gemini Chatbot](https://kavya-gemini-chatbot.streamlit.app/)

## 2. AI-Powered Document Summarizer

A command-line application that extracts and summarizes TXT and PDF documents using Gemini.

### Features

- TXT and PDF text extraction
- Command-line arguments using argparse
- Word and token counting
- Document chunking
- Multi-chunk summarization pipeline
- Automatic summary file generation
- API timeout and exception handling

### Usage

```bash
python day8.py notes.txt
python day8.py sample.pdf
```

Document extraction, token counting, chunking and file saving have been tested. Live summary generation testing remains pending due to API availability errors.

## 3. AI Study Notes Semantic Search

A semantic document retrieval application that searches study notes based on meaning rather than exact keyword matches.

### Features

- Text embeddings using all-MiniLM-L6-v2
- Cosine similarity experiments
- Text chunking with configurable overlap
- Persistent vector storage using ChromaDB
- Automatic indexing of TXT documents
- Dynamic Top-K retrieval
- Source metadata and chunk identification
- Distance-based result ranking
- Interactive Streamlit search interface
- Input validation and database error handling

### Architecture

```text
Document Indexing Pipeline

TXT Documents
      |
Text Extraction
      |
Chunking with Overlap
      |
Embedding Generation
      |
Persistent ChromaDB Storage


Semantic Retrieval Pipeline

User Query
      |
Query Embedding
      |
Vector Similarity Search
      |
Top-K Retrieved Chunks
      |
Streamlit Search Interface
```

### Example Queries

- What is supervised learning?
- What is a primary key?
- How do Python dictionaries work?
- What causes overfitting?

The application displays retrieved text, source filenames, chunk IDs, chunk indices and distance scores.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Google Gemini API | LLM integration |
| Streamlit | Interactive web interfaces |
| ChromaDB | Persistent vector storage and retrieval |
| Sentence Transformers | Text embeddings |
| scikit-learn | Cosine similarity experiments |
| Pydantic | Structured output validation |
| PyPDF | PDF text extraction |
| python-dotenv | Environment variable management |
| Git and GitHub | Version control |

## Project Structure

```text
genai-prompt-engineering/
|-- day1.py
|-- day2.py
|-- day3_chatbot.py
|-- day4.py
|-- day5.py
|-- day6.py
|-- day7.py
|-- day8.py
|-- day9.py
|-- day10.py
|-- day11.py
|-- day12.py
|-- day13.py
|-- chat_app.py
|-- main.py
|-- notes.txt
|-- notes/
|   |-- python.txt
|   |-- ml.txt
|   `-- sql.txt
|-- requirements.txt
|-- requirements-chroma.txt
|-- .gitignore
`-- README.md
```

## Getting Started

### Clone the repository

```bash
git clone https://github.com/kavyachirumallaa-sys/genai-prompt-engineering.git
cd genai-prompt-engineering
```

### Run the Gemini chatbot

Create and activate a virtual environment on Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

Create a `.env` file in the project root:

```text
GEMINI_API_KEY=your_api_key_here
```

Obtain an API key from Google AI Studio. Never commit API keys or environment files.

Run the CLI chatbot:

```bash
python day3_chatbot.py
```

Run the Streamlit chatbot:

```bash
python -m streamlit run chat_app.py
```

### Run the semantic search application

Python 3.13 was used for the ChromaDB environment.

Create a separate virtual environment:

```bash
py -3.13 -m venv .venv-chroma
.venv-chroma\Scripts\activate
python -m pip install -r requirements-chroma.txt
```

Index the sample documents:

```bash
python day12.py
```

Launch the search interface:

```bash
python -m streamlit run day13.py
```

The vector database is generated locally inside the `chroma_db/` directory.

The semantic search application does not require a Gemini API key.

## Learning Progress

| Day | Topic |
|---|---|
| 1 | Prompt engineering and text summarization |
| 2 | Model parameters and context |
| 3 | Conversational chatbot development |
| 4 | System instructions |
| 5 | Streaming, retries and error handling |
| 6 | Structured JSON output and validation |
| 7 | Token counting, cost estimation and sentiment classification |
| 8 | Document summarization |
| 9 | Embeddings and cosine similarity |
| 10 | Text chunking with overlap |
| 11 | ChromaDB and vector retrieval |
| 12 | Persistent document indexing |
| 13 | Streamlit semantic search interface |

## Testing

The semantic search application has been tested for:

- Persistent document storage
- Retrieval across multiple source documents
- Empty and whitespace-only query validation
- Adjustable Top-K result counts
- Source metadata display

## Current Limitations

- Semantic retrieval may return irrelevant chunks.
- Chunking is word-based rather than token-aware.
- Deleted or shortened documents may require reindexing to remove stale chunks.
- Semantic search currently retrieves document chunks without generating natural-language answers.
- Some Gemini-based features require further live API testing.

## Future Improvements

- Retrieval-Augmented Generation (RAG) using Gemini and ChromaDB
- Source-grounded answer generation
- Document upload and automatic indexing
- Hybrid search and reranking
- Relevance filtering
- Automated retrieval evaluation
- Persistent chatbot conversation history
- Improved application error handling

## Deployment

The Gemini chatbot is deployed on Streamlit Community Cloud, with API credentials configured through Streamlit Secrets.

The semantic search application currently runs locally.

## Author

Kavya

[GitHub Repository](https://github.com/kavyachirumallaa-sys/genai-prompt-engineering)