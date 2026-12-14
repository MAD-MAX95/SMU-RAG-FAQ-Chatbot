import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

# Available Groq models
AVAILABLE_MODELS = {
    "GPT OSS 20B": "openai/gpt-oss-20b",
    "GPT OSS 120B": "openai/gpt-oss-120b",
    "Qwen 3.8 27B": "qwen/qwen3.8-27b"
}


def generate_answer(
    query,
    retrieved_docs,
    selected_model="openai/gpt-oss-20b"
):

    llm = ChatGroq(
        model=selected_model,
        temperature=0
    )

    # Add source numbers to retrieved documents
    context_parts = []

    for i, doc in enumerate(retrieved_docs, start=1):

        context_parts.append(
            f"""
            [Source {i}]
            FAQ Question: {doc['metadata']['question']}

            Content:
            {doc['text']}
            """
        )

    context = "\n\n".join(context_parts)

    prompt = f"""
    You are a helpful FAQ chatbot.

    Answer the user's question using ONLY the retrieved sources.

    Rules:
    1. Do not use external knowledge.
    2. Do not invent information.
    3. Every factual claim must be supported by a retrieved source.
    4. Cite sources using [Source 1], [Source 2], etc.
    5. Only cite sources that support the claim.
    6. If the answer is unavailable, respond EXACTLY with:
       I could not find this information in the provided dataset.
    7. Keep your answer clear and concise.

    Retrieved Sources:
    {context}

    User Question:
    {query}

    Answer:
    """


    response = llm.invoke(prompt)

    content = response.content
    if isinstance(content, str):
        return content.strip()

    return "".join(
        part if isinstance(part, str) else str(part.get("text", ""))
        for part in content
    ).strip()