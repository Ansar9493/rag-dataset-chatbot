from sentence_transformers import SentenceTransformer

def load_embedding_model():
    model = SentenceTransformer("all-MiniLM-L6-v2")
    return model 

def generate_embeddings(documents):

    model = load_embedding_model()

    embeddings = model.encode(
        documents,
        convert_to_numpy = True,
        normalize_embeddings = True
    )

    return embeddings