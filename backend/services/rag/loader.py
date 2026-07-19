from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    Docx2txtLoader,
)

from services.rag.chunker import splitter


def load_document(path: str):

    extension = Path(path).suffix.lower()

    if extension == ".pdf":
        loader = PyPDFLoader(path)

    elif extension in [".txt", ".md"]:
        loader = TextLoader(path, encoding="utf-8")

    elif extension in [".docx", ".doc"]:
        loader = Docx2txtLoader(path)

    else:
        raise Exception("Unsupported file type")

    documents = loader.load()

    return splitter.split_documents(documents)