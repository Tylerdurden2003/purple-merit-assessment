# ingest.py
# Builds the ChromaDB vector store from policy documents
# ChromaDB over FAISS here because metadata filtering lets us
# tag each chunk with source URL and section — makes citations cleaner

import chromadb
from chromadb.utils import embedding_functions
from policies import POLICIES
import re
import os

CHUNK_SIZE = 80
CHUNK_OVERLAP = 15


def clean_text(text: str) -> str:
    """Remove extra whitespace and normalize text"""
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r' {2,}', ' ', text)
    return text.strip()


def chunk_text(text: str, chunk_size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> list:
    """
    Word-based chunking with overlap.
    Word-based rather than character-based so we don't split
    mid-sentence which breaks citation context.
    """
    words = text.split()
    chunks = []
    start = 0

    while start < len(words):
        end = min(start + chunk_size, len(words))
        chunk = ' '.join(words[start:end])
        chunks.append(chunk)
        if end == len(words):
            break
        start += chunk_size - overlap

    return chunks


def extract_section(text: str, chunk: str) -> str:
    """Try to find which section heading this chunk falls under"""
    lines = text.split('\n')
    current_section = "General"

    for line in lines:
        if line.strip().startswith('Section') and ':' in line:
            current_section = line.strip()
        # check if our chunk text appears after this section heading
        section_pos = text.find(current_section)
        chunk_pos = text.find(chunk[:50])  # use first 50 chars to locate
        if chunk_pos > section_pos:
            continue
        else:
            break

    return current_section


def build_index():
    print("Building ChromaDB index from policy documents...")

    # use sentence transformers for embeddings — free, no API key needed
    # all-MiniLM-L6-v2 is lightweight but good enough for policy retrieval
    embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="all-MiniLM-L6-v2"
    )

    client = chromadb.PersistentClient(path="./chroma_db")

    # delete existing collection if rebuilding
    try:
        client.delete_collection("shopmart_policies")
        print("Deleted existing collection, rebuilding...")
    except:
        pass

    collection = client.create_collection(
        name="shopmart_policies",
        embedding_function=embedding_fn,
        # cosine similarity for semantic search
        metadata={"hnsw:space": "cosine"}
    )

    all_chunks = []
    all_ids = []
    all_metadatas = []

    chunk_id = 0
    for doc in POLICIES:
        cleaned = clean_text(doc["content"])
        chunks = chunk_text(cleaned)

        print(f"  {doc['title']}: {len(chunks)} chunks")

        for i, chunk in enumerate(chunks):
            all_chunks.append(chunk)
            all_ids.append(f"chunk_{chunk_id}")
            all_metadatas.append({
                "source_title": doc["title"],
                "source_url": doc["url"],
                "chunk_index": i,
                "doc_index": POLICIES.index(doc),
                "date_accessed": "2026-03-27"
            })
            chunk_id += 1

    # add in batches to avoid memory issues
    batch_size = 50
    for i in range(0, len(all_chunks), batch_size):
        collection.add(
            documents=all_chunks[i:i+batch_size],
            ids=all_ids[i:i+batch_size],
            metadatas=all_metadatas[i:i+batch_size]
        )

    print(f"\nIndex built successfully!")
    print(f"Total chunks indexed: {chunk_id}")
    print(f"Total documents: {len(POLICIES)}")
    return collection


def get_collection():
    """Load existing collection"""
    embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="all-MiniLM-L6-v2"
    )
    client = chromadb.PersistentClient(path="./chroma_db")
    return client.get_collection(
        name="shopmart_policies",
        embedding_function=embedding_fn
    )


if __name__ == "__main__":
    build_index()
