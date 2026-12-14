# RAG-Based FAQ Chatbot

## 1. Project Overview

The RAG-Based FAQ Chatbot is an AI-powered question-answering application that allows users to ask questions about Saint Mary's University (SMU).

The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from an FAQ dataset and generate answers using a Large Language Model.

The chatbot is designed to provide context-based responses and avoid generating unsupported information.

## 2. Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Sentence Transformers
- FAISS
- LangChain
- Groq API
- Python-dotenv

## 3. System Architecture

The application follows this workflow:

1. Load the FAQ dataset from a CSV file.
2. Clean and preprocess the dataset.
3. Convert FAQ records into searchable documents.
4. Generate embeddings using Sentence Transformers.
5. Store embeddings in a FAISS vector index.
6. Convert user questions into embeddings.
7. Retrieve the top 3 most relevant FAQ documents.
8. Pass the retrieved context and user question to the Groq LLM.
9. Generate a context-grounded response.
10. Display the answer through a Streamlit interface.

## 4. Dataset

Dataset: SMU FAQ Dataset

Source: Hugging Face – tootooba/SMU_FAQDataset

The dataset contains 250 FAQ records with two columns:

- question
- answer

## 5. Installation and Setup

### Step 1: Clone or download the project

Open the project directory in VS Code.

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure the Groq API key

Create a `.env` file in the project root directory.

Add:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your actual API key.

Never share or upload your API key.

## 6. Running the Application

Start the Streamlit application:

```bash
streamlit run streamlit_app.py
```

The application will open in your browser.

Enter a question in the chat interface to interact with the FAQ chatbot.

## 7. Grounded Response Handling

The chatbot uses retrieved FAQ documents as context for answer generation.

The LLM is instructed to answer only using the retrieved information.

When the requested information cannot be found in the provided context, the chatbot returns:

"I could not find this information in the provided dataset."

A similarity threshold is also applied before sending retrieved documents to the LLM.

## 8. Project Structure

```text
RAG BASED FAQ Chatbot/
│
├── data/
│   └── faq_data_cleaned.csv
│
├── src/
│   ├── __init__.py
│   ├── preprocessing.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├──