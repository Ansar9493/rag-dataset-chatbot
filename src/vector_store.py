
import chromadb
from pathlib import Path


def create_vector_store(documents, embeddings, df):
    # Create a folder to store the database permanently
    project_folder = Path(__file__).resolve().parent.parent
    database_path = project_folder / "chroma_db"

    # Create a persistent ChromaDB client
    client = chromadb.PersistentClient(path=str(database_path))

    # Create or access a collection
    collection = client.get_or_create_collection(
        name="institution_courses"
    )

    # Prepare unique IDs for each document
    ids = [f"document_{i}" for i in range(len(documents))]

    # Prepare metadata for each document
    metadatas = []

    for _, row in df.iterrows():
        metadata = {
            "institution_name": str(row["institution_name"]),
            "state": str(row["state"]),
            "approved_course": str(row["approved_course"]),
            "source_page": int(row["source_page"])
        }
        metadatas.append(metadata)

    # Store documents, embeddings, and metadata
    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )

    return collection
