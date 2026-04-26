"""
Helper utilities for loading and indexing code files into the vector store.
Run this once to ingest all files from data/code_files/ into ChromaDB.
"""
import os
from pathlib import Path
from rag.chunker import chunk_code
from rag.vector_store import add_documents
from config.settings import settings


EXTENSION_LANGUAGE_MAP = {
    ".py": "python",
    ".js": "javascript",
    ".ts": "javascript",
    ".sql": "sql",
}


def ingest_code_files():
    """Walk data/code_files/ and index every code file into ChromaDB."""
    base = Path(settings.code_files_path)
    total = 0

    for filepath in base.rglob("*"):
        if not filepath.is_file():
            continue
        language = EXTENSION_LANGUAGE_MAP.get(filepath.suffix.lower())
        if not language:
            continue

        code = filepath.read_text(encoding="utf-8", errors="ignore")
        chunks = chunk_code(code, language=language)
        metadatas = [{"language": language, "source": str(filepath)} for _ in chunks]
        add_documents(chunks, metadatas)
        total += len(chunks)
        print(f"  Indexed {filepath.name} → {len(chunks)} chunks")

    print(f"\nDone. Total chunks indexed: {total}")


if __name__ == "__main__":
    ingest_code_files()
