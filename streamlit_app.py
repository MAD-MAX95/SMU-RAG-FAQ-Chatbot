import streamlit as st
import pandas as pd
import hashlib
from io import BytesIO

from src.preprocessing import create_documents
from src.embeddings import generate_embeddings
from src.vector_store import create_vector_store
from src.retriever import retrieve_documents, model
from src.llm import generate_answer, AVAILABLE_MODELS


st.set_page_config(
    page_title="RAG Based FAQ Chatbot",
    page_icon="🎓",
    layout="wide"
)

FALLBACK = "I could not find this information in the provided dataset."
THRESHOLD = 0.40


# Load and process dataset
@st.cache_resource
def load_pipeline(file_bytes, file_type, question_col, answer_col):

    if file_type == "csv":
        df = pd.read_csv(BytesIO(file_bytes))

    else:
        df = pd.read_json(BytesIO(file_bytes))

    # Validate columns
    if question_col not in df.columns or answer_col not in df.columns:
        raise ValueError("Selected columns are not available.")

    # Standardize column names
    df = df[[question_col, answer_col]].copy()

    df.columns = ["question", "answer"]

    df = df.dropna()

    df["question"] = df["question"].astype(str).str.strip()
    df["answer"] = df["answer"].astype(str).str.strip()

    df = df[
        (df["question"] != "") &
        (df["answer"] != "")
    ]

    df = df.drop_duplicates().reset_index(drop=True)

    if df.empty:
        raise ValueError("The dataset contains no valid records.")

    documents = create_documents(df)

    embeddings = generate_embeddings(documents)

    index = create_vector_store(embeddings)

    return documents, index, len(df)


# Sidebar
st.sidebar.title("⚙️ Dataset Settings")
st.sidebar.subheader("🤖 LLM Settings")

selected_model_name = st.sidebar.selectbox(
    "Choose Language Model",
    list(AVAILABLE_MODELS.keys())
)

selected_model = AVAILABLE_MODELS[selected_model_name]

st.sidebar.success(f"Selected: {selected_model_name}")

dataset_option = st.sidebar.radio(
    "Choose Dataset",
    ["Default SMU FAQ Dataset", "Upload Your Own Dataset"]
)


# Default dataset
if dataset_option == "Default SMU FAQ Dataset":

    with open("data/faq_data.csv", "rb") as file:
        file_bytes = file.read()

    file_type = "csv"
    question_col = "question"
    answer_col = "answer"

    dataset_name = "SMU FAQ Dataset"


# Custom dataset
else:

    uploaded_file = st.sidebar.file_uploader(
        "Upload CSV or JSON",
        type=["csv", "json"]
    )

    if uploaded_file is None:
        st.info("Please upload a CSV or JSON dataset to continue.")
        st.stop()

    file_bytes = uploaded_file.getvalue()

    file_type = uploaded_file.name.split(".")[-1].lower()

    try:

        if file_type == "csv":
            preview_df = pd.read_csv(BytesIO(file_bytes))
        else:
            preview_df = pd.read_json(BytesIO(file_bytes))

    except Exception as e:
        st.error(f"Unable to read dataset: {e}")
        st.stop()

    if len(preview_df.columns) < 2:
        st.error("Your dataset must contain at least two columns.")
        st.stop()

    st.sidebar.success("Dataset uploaded successfully!")

    question_col = st.sidebar.selectbox(
        "Select Question Column",
        preview_df.columns
    )

    answer_col = st.sidebar.selectbox(
        "Select Answer Column",
        preview_df.columns
    )

    if question_col == answer_col:
        st.error("Please select two different columns.")
        st.stop()

    dataset_name = uploaded_file.name


# Build pipeline
try:

    documents, index, record_count = load_pipeline(
        file_bytes,
        file_type,
        question_col,
        answer_col
    )

except Exception as e:
    st.error(f"Error processing dataset: {e}")
    st.stop()


# Reset conversation when dataset changes
dataset_signature = hashlib.md5(
    file_bytes + question_col.encode() + answer_col.encode()
).hexdigest()

if st.session_state.get("dataset_signature") != dataset_signature:

    st.session_state.messages = []

    st.session_state.dataset_signature = dataset_signature


# Main interface
st.title("🤖 RAG-Based Dataset Chatbot")

st.write(
    "Ask questions about your dataset. "
    "Answers are generated using retrieved information."
)

st.success(
    f"Active Dataset: {dataset_name} | Records Loaded: {record_count}"
)


# Display conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat input
query = st.chat_input("Ask a question about your dataset...")


if query:

    st.session_state.messages.append(
        {"role": "user", "content": query}
    )

    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):

        with st.spinner("Searching dataset..."):

            retrieved_docs, scores = retrieve_documents(
                query,
                model,
                index,
                documents,
                k=3
            )

            if scores[0] < THRESHOLD:

                answer = FALLBACK

            else:

                answer = generate_answer(
                    query,
                    retrieved_docs,
                    selected_model
                )

            st.markdown(answer)

            # Retrieved sources
            
            with st.expander("📚 View Retrieved Sources"):

                for i, (doc, score) in enumerate(
                    zip(retrieved_docs, scores), start=1
                ):

                    st.markdown(f"### Source {i}")

                    st.markdown(
                        f"**Question:** {doc['metadata']['question']}"
                    )

                    st.caption(
                        f"Similarity Score: {score:.4f}"
                    )

                    st.markdown("**Retrieved Content:**")

                    st.write(doc["text"])

                    st.divider()
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )
