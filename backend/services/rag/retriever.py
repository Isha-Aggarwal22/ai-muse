from services.rag.vector_store import vector_store


def retrieve(
    question: str,
    chat_id: int,
    k: int = 4,
):
    """
    Retrieve the most relevant chunks for the current chat.
    """

    return vector_store.similarity_search(
        query=question,
        k=k,
        filter={
            "chat_id": chat_id,
        },
    )