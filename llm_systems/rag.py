import os
from pathlib import Path

from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document


CHROMA_PERSIST_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".chroma")
STORY_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "sources", "story.md")
COLLECTION_NAME = "story"


def load_and_chunk_story(chunk_size: int = 500, chunk_overlap: int = 100) -> list[Document]:
    """Read story.md and split it into chunks for embedding."""
    text = Path(STORY_PATH).read_text(encoding="utf-8")

    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk_text = text[start:end]
        chunks.append(Document(page_content=chunk_text, metadata={"source": "story.md", "start": start}))
        start += chunk_size - chunk_overlap

    return chunks


def get_vectorstore() -> Chroma:
    """Get or create the ChromaDB vectorstore with the story embedded."""
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

    vectorstore = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=CHROMA_PERSIST_DIR,
    )

    # Only load documents if the collection is empty
    if vectorstore._collection.count() == 0:
        docs = load_and_chunk_story()
        vectorstore.add_documents(docs)

    return vectorstore


def retrieve(query: str, k: int = 4) -> str:
    """Retrieve the most relevant story chunks for a query."""
    vectorstore = get_vectorstore()
    results = vectorstore.similarity_search(query, k=k)
    return "\n\n---\n\n".join(doc.page_content for doc in results)
