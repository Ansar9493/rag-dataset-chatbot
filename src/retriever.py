
def retrieve_documents(
    question,
    embedding_model,
    collection,
    top_k=3,
    similarity_threshold=0.35
):
    # Convert the question into an embedding
    question_embedding = embedding_model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    # Get available metadata values from the collection
    stored_data = collection.get(include=["metadatas"])
    metadatas = stored_data["metadatas"]

    # Identify exact state and course names mentioned in the question
    question_lower = question.lower()

    states = {
        metadata["state"]
        for metadata in metadatas
        if metadata.get("state", "").lower() in question_lower
    }

    courses = {
        metadata["approved_course"]
        for metadata in metadatas
        if metadata.get("approved_course", "").lower() in question_lower
    }

    # Build metadata filters
    filters = []

    if states:
        filters.append({"state": {"$in": list(states)}})

    if courses:
        filters.append({
            "approved_course": {"$in": list(courses)}
        })

    where_filter = None

    if len(filters) == 1:
        where_filter = filters[0]
    elif len(filters) > 1:
        where_filter = {"$and": filters}

    # Search ChromaDB
    query_arguments = {
        "query_embeddings": question_embedding.tolist(),
        "n_results": top_k,
        "include": ["documents", "metadatas", "distances"]
    }

    if where_filter:
        query_arguments["where"] = where_filter

    results = collection.query(**query_arguments)

    retrieved_documents = []

    for document, metadata, distance in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    ):
        similarity = 1 - (distance / 2)

        if similarity >= similarity_threshold:
            retrieved_documents.append({
                "document": document,
                "metadata": metadata,
                "similarity": round(similarity, 4)
            })

    return retrieved_documents
