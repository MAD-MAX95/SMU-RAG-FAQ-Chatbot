import pandas as pd

from src.preprocessing import create_documents
from src.embeddings import generate_embeddings
from src.vector_store import create_vector_store
from src.retriever import retrieve_documents, model
from src.llm import generate_answer


# Step 1: Load dataset
df = pd.read_csv("data/faq_data.csv")

# Step 2: Create documents
documents = create_documents(df)

# Step 3: Generate embeddings
embeddings = generate_embeddings(documents)

# Step 4: Create FAISS index
index = create_vector_store(embeddings)


# Step 5: Chat loop
print("\n===== FAQ RAG CHATBOT =====")
print("Type 'exit' to quit.\n")

while True:

    query = input("You: ")

    if query.lower() == "exit":
        print("Goodbye!")
        break

    # Step 6: Retrieve relevant documents
    retrieved_docs, scores = retrieve_documents(
        query, model, index, documents, k=3
    )

    # Step 7: Generate answer
    answer = generate_answer(query, retrieved_docs)

    print("\nChatbot:", answer)
    print("\n" + "-" * 60)
