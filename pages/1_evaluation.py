
import streamlit as st
import pandas as pd

from src.preprocessing import create_documents
from src.embeddings import generate_embeddings
from src.vector_store import create_vector_store
from src.retriever import retrieve_documents, model
from src.llm import generate_answer


# Page configuration
st.set_page_config(
    page_title="RAG Evaluation",
    page_icon="📊",
    layout="wide"
)

st.title("📊 RAG Chatbot Evaluation")
st.write(
    "Evaluate retrieval accuracy and fallback performance "
    "using predefined test questions."
)

THRESHOLD = 0.40

FALLBACK = (
    "I could not find this information in the provided dataset."
)


# Load RAG pipeline
@st.cache_resource
def load_pipeline():

    df = pd.read_csv("data/faq_data.csv")

    documents = create_documents(df)

    embeddings = generate_embeddings(documents)

    index = create_vector_store(embeddings)

    return documents, index


documents, index = load_pipeline()


# Evaluation test cases
test_cases = [

    {
        "id": "T01",
        "question": "When can I apply at SMU?",
        "expected_source": "When can I apply at SMU?"
    },

    {
        "id": "T02",
        "question": "What are the admission requirements for international students?",
        "expected_source": None
    },

    {
        "id": "T03",
        "question": "What is the university's ranking?",
        "expected_source": None
    },

    {
        "id": "T04",
        "question": "Can international students work during co-op?",
        "expected_source": "For co-op program, what if I am an international student?"
    },

    {
        "id": "T05",
        "question": "Can I hire an international student for co-op?",
        "expected_source": "For co-op, can I hire an international student?"
    },

    {
        "id": "T06",
        "question": "What paperwork does an employer need to hire an international student?",
        "expected_source": "Is there any additional paperwork employer needs to complete if they hire an international student?"
    },

    {
        "id": "T07",
        "question": "How do I apply for SMU residence?",
        "expected_source": "How do I apply for SMU residence?"
    },

    {
        "id": "T08",
        "question": "What is the SMU Academic Calendar?",
        "expected_source": "What is the SMU Academic Calendar? Why do I need it? How do I get one?"
    },

    {
        "id": "T09",
        "question": "What courses should I choose?",
        "expected_source": "What courses do I choose?"
    },

    {
        "id": "T10",
        "question": "What is the weather in Hyderabad today?",
        "expected_source": None
    }

]


# Run evaluation
if st.button("Run Evaluation", type="primary"):

    results = []

    progress = st.progress(0)

    status = st.empty()

    for position, test in enumerate(test_cases):

        query = test["question"]

        status.write(
            f"Evaluating {test['id']}: {query}"
        )

        # Retrieve documents
        retrieved_docs, scores = retrieve_documents(
            query,
            model,
            index,
            documents,
            k=3
        )

        top_question = retrieved_docs[0]["metadata"]["question"]

        # Generate answer
        if scores[0] < THRESHOLD:

            answer = FALLBACK

        else:

            answer = generate_answer(
                query,
                retrieved_docs
            )

        # Evaluate retrieval and fallback separately
        expected_source = test["expected_source"]

        if expected_source is None:

            retrieval_correct = None

            fallback_correct = answer == FALLBACK

        else:

            retrieval_correct = any(
                doc["metadata"]["question"] == expected_source
                for doc in retrieved_docs
            )

            fallback_correct = None

        # Save results
        results.append({

            "Test ID": test["id"],

            "Question": query,

            "Expected Source": (
                expected_source
                if expected_source
                else "No relevant source"
            ),

            "Retrieved Top Source": top_question,

            "Top Similarity Score": round(
                float(scores[0]), 4
            ),

            "Retrieval Correct": retrieval_correct,

            "Fallback Correct": fallback_correct,

            "Generated Answer": answer

        })

        progress.progress(
            (position + 1) / len(test_cases)
        )

    status.success("Evaluation completed successfully!")

    results_df = pd.DataFrame(results)


    # Separate in-scope and out-of-scope tests
    in_scope = results_df[
        results_df["Expected Source"] != "No relevant source"
    ]

    out_scope = results_df[
        results_df["Expected Source"] == "No relevant source"
    ]


    # Calculate retrieval accuracy
    if len(in_scope) > 0:

        retrieval_accuracy = (
            in_scope["Retrieval Correct"].sum()
            / len(in_scope)
        ) * 100

    else:

        retrieval_accuracy = 0


    # Calculate fallback accuracy
    if len(out_scope) > 0:

        fallback_accuracy = (
            out_scope["Fallback Correct"].sum()
            / len(out_scope)
        ) * 100

    else:

        fallback_accuracy = 0


    # Display metrics
    st.divider()

    st.subheader("Evaluation Metrics")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Test Cases",
        len(results_df)
    )

    col2.metric(
        "Retrieval Accuracy",
        f"{retrieval_accuracy:.1f}%"
    )

    col3.metric(
        "Fallback Accuracy",
        f"{fallback_accuracy:.1f}%"
    )


    # Display detailed results
    st.divider()

    st.subheader("Detailed Evaluation Results")

    st.dataframe(
        results_df,
        use_container_width=True,
        hide_index=True
    )


    # Download report
    csv = results_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download Evaluation Report",
        data=csv,
        file_name="rag_evaluation_report.csv",
        mime="text/csv"
    )


    # Retrieval accuracy chart
    st.divider()

    st.subheader("Retrieval Performance")

    if len(in_scope) > 0:

        correct = int(
            in_scope["Retrieval Correct"].sum()
        )

        incorrect = len(in_scope) - correct

        chart_data = pd.DataFrame({

            "Result": ["Correct", "Incorrect"],

            "Test Cases": [correct, incorrect]

        })

        st.bar_chart(
            chart_data.set_index("Result")
        )


    # Fallback performance
    st.divider()

    st.subheader("Fallback Performance")

    if len(out_scope) > 0:

        st.write(
            f"Correctly rejected unsupported questions: "
            f"{int(out_scope['Fallback Correct'].sum())}"
            f"/{len(out_scope)}"
        )

    else:

        st.write("No out-of-scope questions were evaluated.")
