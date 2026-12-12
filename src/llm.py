
import os
from dotenv import load_dotenv
from google import genai

# Load API key from the .env file
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Check your .env file."
    )

# Connect to Gemini
client = genai.Client(api_key=API_KEY)


def generate_answer(question, retrieved_documents):
    # Refuse if retrieval found no relevant information
    if not retrieved_documents:
        return (
            "I could not find relevant information "
            "in the available dataset to answer this question."
        )

    # Prepare context from retrieved documents
    context = "\n\n".join(
        item["document"] for item in retrieved_documents
    )

    # Create a prompt that restricts answers to retrieved context
    prompt = f"""
You are a dataset question-answering assistant.

Answer the user's question using ONLY the information
provided in the CONTEXT below.

Rules:
1. Do not use outside knowledge.
2. Do not invent facts, names, numbers, or details.
3. If the answer is not available in the context,
   clearly say that the dataset does not contain the information.
4. Keep the answer clear and concise.
5. If multiple institutions match, mention each one.

CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""

    # Generate the answer using Gemini
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
