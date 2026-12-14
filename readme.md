# SMU RAG-Based FAQ Chatbot

[![GitHub](https://img.shields.io/badge/GitHub-Repository-black?logo=github)](https://github.com/MAD-MAX95/SMU-RAG-FAQ-Chatbot)
![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Framework-Streamlit-red?logo=streamlit)

An intelligent FAQ chatbot built using **Retrieval-Augmented Generation (RAG)** to answer questions based on Saint Mary's University (SMU) FAQ data.

The application combines semantic search, vector databases, and Large Language Models (LLMs) to provide context-grounded answers with source citations and fallback handling.

## GitHub Repository

**Repository:** https://github.com/MAD-MAX95/SMU-RAG-FAQ-Chatbot

## Project Overview

Traditional FAQ systems require users to manually search through multiple questions and answers.

This project solves that problem by providing an AI-powered chatbot that accepts natural-language questions and retrieves relevant information from the SMU FAQ dataset.

Using a Retrieval-Augmented Generation architecture, the chatbot retrieves relevant FAQ entries and passes the retrieved context to an LLM to generate accurate and relevant responses.

## Key Features

- **Semantic Search:** Retrieves relevant FAQ entries using Sentence Transformers.
- **FAISS Vector Database:** Enables efficient similarity-based document retrieval.
- **RAG Pipeline:** Generates answers using retrieved FAQ context.
- **Multiple LLM Support:** Supports multiple configured language model providers.
- **Source Citations:** Displays supporting FAQ sources with generated answers.
- **Fallback Mechanism:** Prevents unsupported answers when relevant information is unavailable.
- **Similarity Threshold:** Filters irrelevant retrieval results.
- **Evaluation Dashboard:** Evaluates retrieval and fallback performance using predefined test cases.
- **Interactive Chat Interface:** Provides a conversational experience using Streamlit.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Sentence Transformers | Text embedding generation |
| FAISS | Vector database and similarity search |
| LangChain | LLM integration |
| Groq API | LLM inference |
| Pandas | Dataset processing |
| NumPy | Numerical operations |

## System Architecture

The project follows a Retrieval-Augmented Generation (RAG) architecture.

### Workflow

1. **Dataset Loading:** Load the SMU FAQ dataset from a CSV file.
2. **Data Preprocessing:** Clean and prepare FAQ questions and answers.
3. **Document Creation:** Convert FAQ records into searchable documents.
4. **Embedding Generation:** Generate vector embeddings using Sentence Transformers.
5. **Vector Storage:** Store embeddings in a FAISS vector database.
6. **User Query:** Accept questions through the Streamlit interface.
7. **Semantic Retrieval:** Convert the query into an embedding and retrieve relevant FAQ documents.
8. **Similarity Filtering:** Apply a similarity threshold to filter irrelevant documents.
9. **LLM Generation:** Pass the retrieved context and user question to the selected LLM.
10. **Response Generation:** Generate a context-grounded response with source citations.

When relevant information is unavailable, the chatbot returns:

> I could not find this information in the provided dataset.

## Project Structure

```text
SMU-RAG-FAQ-Chatbot/
│
├── data/
│   └── faq_data.csv
│
├── pages/
│   └── 1_evaluation.py
│
├── screenshots/
│   ├── Evaluation.png
│   ├── Factual.png
│   ├── Homepage.png
│   ├── Out-of-scope.png
│   └── Paraphrased.png
│
├── src/
│   ├── embeddings.py
│   ├── llm.py
│   ├── preprocessing.py
│   ├── retriever.py
│   └── vector_store.py
│
├── app.py
├── streamlit_app.py
├── data_exploration.ipynb
├── requirements.txt
├── readme.md
├── test_report.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/MAD-MAX95/SMU-RAG-FAQ-Chatbot.git

cd SMU-RAG-FAQ-Chatbot
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment.

**Windows:**

```powershell
.venv\Scripts\activate
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Keys

Create a `.env` file in the project root directory.

Add the API keys required by your configured LLM providers.

Example:

```env
GROQ_API_KEY=your_groq_api_key
```

Add other provider credentials if required by your implementation.

**Important:** Never upload your `.env` file or expose API keys publicly.

### 5. Run the Application

```bash
streamlit run streamlit_app.py
```

Open the local URL displayed in your terminal to access the chatbot.

## Sample Questions

Try asking:

- When can I apply at SMU?
- How do I apply for SMU residence?
- Can I hire an international student for co-op?
- What paperwork does an employer need to hire an international student?
- What is the SMU Academic Calendar?
- What courses should I choose?

You can also ask unrelated questions to test the fallback mechanism.

## Screenshots

### Homepage

![Chatbot Homepage](screenshots/Homepage.png)

### Factual Question

![Factual Response](screenshots/Factual.png)

### Paraphrased Question

![Paraphrased Response](screenshots/Paraphrased.png)

### Out-of-Scope Question

![Fallback Response](screenshots/Out-of-scope.png)

### Evaluation Dashboard

![Evaluation Dashboard](screenshots/Evaluation.png)

## Evaluation and Testing

The chatbot was evaluated using 10 predefined test cases covering:

- Direct FAQ questions.
- Paraphrased questions.
- Semantic document retrieval.
- International student and co-op information.
- Residence and academic information.
- Unavailable information.
- Unrelated questions outside the dataset.

### Evaluation Summary

| Metric | Result |
|---|---:|
| Total Test Cases | 10 |
| Passed | 10 |
| Failed | 0 |
| Pass Percentage | 100% |
| Relevant Retrieval Cases | 8 |
| Correct Fallback Cases | 2 |

The evaluation achieved a 100% pass rate across the 10 predefined test cases.

Refer to [`test_report.md`](test_report.md) for detailed testing results.

## Future Improvements

- Improve retrieval accuracy using advanced embedding models.
- Support additional document formats such as PDF and DOCX.
- Introduce conversation memory for better follow-up questions.
- Deploy the application to a cloud platform.
- Expand the FAQ dataset with additional university information.

## Conclusion

This project demonstrates the practical implementation of a Retrieval-Augmented Generation chatbot using semantic search, vector databases, and Large Language Models.

It provides an interactive question-answering experience while prioritizing information retrieved from the supplied FAQ dataset.

---

**Project:** SMU RAG-Based FAQ Chatbot  
**Domain:** Generative AI / Natural Language Processing  
**Language:** Python  
**Repository:** [MAD-MAX95/SMU-RAG-FAQ-Chatbot](https://github.com/MAD-MAX95/SMU-RAG-FAQ-Chatbot)
