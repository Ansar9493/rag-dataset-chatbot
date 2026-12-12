
from sentence_transformers import SentenceTransformer

from src.data_loader import load_dataset
from src.preprocessing import preprocess_dataset, create_documents
from src.embeddings import generate_embeddings
from src.vector_store import create_vector_store
from src.retriever import retrieve_documents
from src.llm import generate_answer


class DatasetChatbot:

    def __init__(self):
        # Load and prepare the dataset
        df = preprocess_dataset(load_dataset())
        documents = create_documents(df)

        # Generate embeddings
        self.embedding_model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        embeddings = self.embedding_model.encode(
            documents,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        # Store documents in ChromaDB
        self.collection = create_vector_store(
            documents,
            embeddings,
            df
        )

    def ask(self, question):
        # Retrieve relevant documents
        retrieved_documents = retrieve_documents(
            question,
            self.embedding_model,
            self.collection
        )

        # Generate an answer using Gemini
        answer = generate_answer(
            question,
            retrieved_documents
        )

        return {
            "question": question,
            "answer": answer,
            "sources": retrieved_documents
        }
