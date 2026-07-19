from langchain_chroma import Chroma

from services.rag.embeddings import embeddings

vector_store = Chroma(
    collection_name="ai_muse",
    embedding_function=embeddings,
    persist_directory="storage/chroma",
)