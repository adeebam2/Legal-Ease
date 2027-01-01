# ⚖️ LegalEase AI
### An AI-Powered Legal Information Retrieval and Assistance System

LegalEase AI is an intelligent legal assistance platform designed to simplify access to legal information through Natural Language Processing (NLP), semantic search, and transformer-based models.

The system enables users to explore legal information, retrieve relevant legal provisions, understand complex legal documents, and obtain simplified summaries through an interactive interface.

The project focuses on making legal information more accessible by combining semantic understanding, information retrieval, and automated text summarization.

---

## 🚀 Key Features

- **Semantic Search:** Retrieves relevant legal provisions based on the meaning and context of user queries rather than relying exclusively on exact keyword matching.

- **Intent Detection:** Identifies the purpose of user queries, such as definitions, penalties, legal sections, and case-related questions.

- **AI-Powered Summarization:** Uses transformer-based summarization to convert lengthy legal content into shorter, more understandable explanations.

- **Legal Document Processing:** Extracts structured information from legal documents and organizes it for efficient retrieval.

- **Contextual Retrieval:** Uses sentence embeddings and cosine similarity to identify relevant legal sections.

- **Interactive Interface:** Provides dedicated modules for document uploads, legal queries, summaries, and court reminders through Streamlit.

---

## 🧠 Technical Architecture

The system combines multiple NLP components to process and retrieve legal information.

### 1. Semantic Understanding

**Model:** Sentence Transformers – `all-MiniLM-L6-v2`

- Converts legal queries and document sections into dense vector embeddings.
- Uses cosine similarity to identify semantically relevant legal provisions.
- Helps retrieve information even when users phrase queries differently from the original legal text.

### 2. Text Summarization

**Model:** `sshleifer/distilbart-cnn-12-6`

- Uses a transformer-based summarization pipeline.
- Generates shorter versions of lengthy legal provisions.
- Helps users understand complex legal language.

### 3. Intent Detection

Uses query-based classification to identify different categories of legal questions, including:

- Definitions
- Penalties and punishments
- Legal sections
- Case-related queries
- General legal queries

### 4. Document Processing

Uses PDF extraction and text-processing techniques to:

- Extract legal sections.
- Identify section numbers and titles.
- Organize legal provisions into structured JSON files.
- Extract references between legal sections.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| NLP | Natural Language Processing |
| Embedding Model | Sentence Transformers |
| Summarization | DistilBART |
| Deep Learning | PyTorch |
| Transformer Framework | Hugging Face Transformers |
| Similarity Search | Cosine Similarity |
| Data Processing | JSON, Regex |
| Document Extraction | pdfplumber |

---

## 🔄 Workflow

1. **Document Extraction:** Legal documents are processed to extract individual sections and relevant information.

2. **Data Structuring:** Extracted legal provisions are organized into structured JSON files.

3. **Query Processing:** Users submit natural-language legal queries.

4. **Intent Identification:** The system identifies the category of the query.

5. **Semantic Retrieval:** Sentence Transformers generate embeddings, and cosine similarity identifies relevant legal provisions.

6. **Summarization:** Retrieved legal content is passed through the DistilBART summarization pipeline.

7. **Result Presentation:** Relevant legal information and simplified summaries are presented through the application.

---

## 💡 Improvements and Development Focus

The project explores several ways to improve the quality and relevance of AI-powered legal information retrieval.

### Existing Implementation

- Integrated semantic embeddings to move beyond basic keyword-based retrieval.
- Introduced intent-based query categorization.
- Combined semantic similarity with transformer-based summarization.
- Structured extracted legal information for easier retrieval.
- Developed an interactive Streamlit interface for accessing different legal assistance modules.

### Further Improvements

The following improvements are planned to strengthen the system:

**1. Retrieval Accuracy Optimization**
- Experiment with different retrieval configurations.
- Introduce Top-K retrieval to retrieve multiple relevant legal provisions.
- Evaluate retrieval quality using Precision@K and Recall@K.

**2. Improved Query Understanding**
- Improve intent classification for differently phrased queries.
- Handle ambiguous and context-dependent legal questions.
- Explore more robust query-processing techniques.

**3. Summarization Quality Evaluation**
- Evaluate generated summaries against reference summaries.
- Explore ROUGE-based evaluation.
- Assess factual consistency and preservation of important legal information.

**4. Performance Optimization**
- Cache document embeddings instead of recalculating them for every query.
- Optimize model loading and inference.
- Explore efficient retrieval pipelines for larger legal datasets.

---

## 📊 Evaluation Strategy

The system can be evaluated across three major dimensions:

| Component | Evaluation Metric | Objective |
|---|---|---|
| Semantic Retrieval | Precision@K | Measure relevance of retrieved legal sections |
| Semantic Retrieval | Recall@K | Measure how many relevant sections are retrieved |
| Text Summarization | ROUGE | Compare generated summaries with reference summaries |
| Query Understanding | Accuracy, Precision, Recall, F1-score | Evaluate intent classification |
| System Performance | Response Time | Measure query-processing efficiency |

Quantitative evaluation results will be documented after conducting experiments on a curated test set.

---

## 📁 Project Structure

```text
Legal-Case/
│
├── data/
│   ├── legal_book_sections.json
│   └── act_info.json
│
├── frontend/
│
├── app.py
├── app1.py
├── legal_assistant.py
├── case_matcher_offline.py
├── scraper.py
├── convert_to_act_info.py
│
├── LegalEase.ipynb
├── Lawyer.pdf
├── requirements.txt
└── README.md
```

*Note: The data files and frontend components should match the actual contents of the repository.*

---

## 🎯 Project Objective

The objective of LegalEase AI is to explore how NLP and transformer-based models can improve information retrieval, document understanding, and accessibility in the legal domain.

The project demonstrates the practical application of semantic embeddings, intent detection, information retrieval, and transformer-based summarization in an AI-powered application.

---

## 🔮 Future Scope

- Integration of Retrieval-Augmented Generation (RAG).
- Context-aware multi-turn legal conversations.
- Improved legal-domain summarization.
- Advanced semantic retrieval and reranking.
- Evaluation using larger legal query datasets.
- Integration of more advanced language models.

---

## 👩‍💻 Developer

**Rachana Bera**

B.Tech – Computer Engineering

GitHub: [Rachanabera](https://github.com/Rachanabera)

---

**Disclaimer:** LegalEase AI is an educational project intended to assist with legal information retrieval and understanding. It is not a substitute for professional legal advice.
